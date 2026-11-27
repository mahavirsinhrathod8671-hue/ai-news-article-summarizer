import re
from functools import lru_cache

MODEL_NAME = "sshleifer/distilbart-cnn-12-6"

def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text

@lru_cache(maxsize=1)
def _load_pipeline():
    from transformers import pipeline
    return pipeline("summarization", model=MODEL_NAME, tokenizer=MODEL_NAME)

def _chunks(text: str, max_words: int = 650):
    words = text.split()
    for start in range(0, len(words), max_words):
        yield " ".join(words[start:start + max_words])

def summarize_text(text: str, max_words: int = 150) -> str:
    text = clean_text(text)
    if not text:
        raise ValueError("No article text was provided.")
    summarizer = _load_pipeline()
    chunk_summaries = []
    for chunk in _chunks(text):
        if len(chunk.split()) < 35:
            chunk_summaries.append(chunk)
            continue
        result = summarizer(chunk, max_length=max(55, min(max_words, 180)),
                            min_length=25, do_sample=False, truncation=True)
        chunk_summaries.append(result[0]["summary_text"].strip())
    combined = " ".join(chunk_summaries)
    if len(chunk_summaries) > 1 and len(combined.split()) > max_words * 1.5:
        result = summarizer(combined, max_length=max_words, min_length=35,
                            do_sample=False, truncation=True)
        combined = result[0]["summary_text"].strip()
    return combined

def extract_key_points(text: str, limit: int = 5):
    # Lightweight sentence ranking: prioritize sentences containing frequent,
    # meaningful terms and return the strongest original sentences.
    text = clean_text(text)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    stop = set("the a an and or but if in on at to for of from by with is are was were be been being this that these those it its as".split())
    words = re.findall(r"[a-zA-Z][a-zA-Z'-]{2,}", text.lower())
    freq = {}
    for w in words:
        if w not in stop:
            freq[w] = freq.get(w, 0) + 1
    ranked = []
    for idx, sentence in enumerate(sentences):
        tokens = [w for w in re.findall(r"[a-zA-Z][a-zA-Z'-]{2,}", sentence.lower()) if w not in stop]
        if len(tokens) < 6:
            continue
        score = sum(freq.get(w, 0) for w in tokens) / (len(tokens) ** 0.5)
        ranked.append((score, idx, sentence.strip()))
    return [s for _, _, s in sorted(ranked, reverse=True)[:limit]]

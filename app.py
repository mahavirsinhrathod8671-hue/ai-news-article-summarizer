import streamlit as st
from summarizer import summarize_text, extract_key_points, clean_text
from article_fetcher import fetch_article
from voice import make_audio
from pathlib import Path

st.set_page_config(page_title="Briefly AI | News Summarizer", page_icon="📰", layout="wide")
st.markdown("""
<style>
.main {background:#f7f8fc}
.block-container {padding-top:2rem; max-width:1150px}
.hero {padding:24px 28px; border-radius:18px; background:linear-gradient(120deg,#172554,#4338ca); color:white}
.hero h1 {font-size:2.1rem; margin:0}
.hero p {color:#dbeafe; margin:8px 0 0}
.stButton>button {border-radius:10px; font-weight:600}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>📰 Briefly AI</h1><p>Turn long articles into clear summaries, key takeaways and spoken briefings.</p></div>', unsafe_allow_html=True)
st.write("")
left, right = st.columns([1.65, 1])
with left:
    mode = st.radio("Choose input", ["Paste text", "Article URL"], horizontal=True)
    source_text = ""
    source_url = ""
    if mode == "Paste text":
        source_text = st.text_area("Paste your article or news text", height=260,
                                   placeholder="Paste a long article here...")
    else:
        source_url = st.text_input("Article URL", placeholder="https://example.com/news/article")
        if st.button("Fetch article", use_container_width=False):
            if source_url.strip():
                with st.spinner("Reading article..."):
                    try:
                        st.session_state["fetched_text"] = fetch_article(source_url.strip())
                        st.success("Article extracted. Review it below.")
                    except Exception as e:
                        st.error(f"Could not extract the article: {e}")
        source_text = st.text_area("Extracted article text (editable)", height=220,
                                   value=st.session_state.get("fetched_text", ""))
with right:
    st.subheader("Summary settings")
    style = st.selectbox("Summary length", ["Short", "Balanced", "Detailed"], index=1)
    max_words = {"Short": 80, "Balanced": 150, "Detailed": 250}[style]
    st.caption("Long articles are split into manageable sections before summarizing.")
    st.info("Tip: For best results, paste the article text or use a publicly accessible article URL.")
    st.subheader("What you get")
    st.markdown("✓ Main summary\n\n✓ Key takeaways\n\n✓ Text-to-speech audio\n\n✓ Downloadable notes")

if st.button("✨ Generate summary", type="primary", use_container_width=True):
    text = clean_text(source_text)
    if len(text.split()) < 40:
        st.warning("Please provide at least 40 words so the summary has enough context.")
    else:
        with st.spinner("AI is reading and summarizing... First run may download the language model."):
            try:
                summary = summarize_text(text, max_words=max_words)
                points = extract_key_points(text, limit=5)
                st.session_state["summary"] = summary
                st.session_state["points"] = points
                st.session_state["original"] = text
            except Exception as e:
                st.error(f"Summarization failed: {e}")
                st.info("Check the setup guide and ensure the model can be downloaded.")
if "summary" in st.session_state:
    st.divider()
    st.subheader("🧠 AI Summary")
    st.write(st.session_state["summary"])
    st.subheader("📌 Key takeaways")
    for i, point in enumerate(st.session_state["points"], 1):
        st.markdown(f"**{i}.** {point}")
    c1, c2 = st.columns(2)
    with c1:
        notes = "# Briefly AI — Article Notes\n\n## Summary\n" + st.session_state["summary"] + "\n\n## Key takeaways\n" + "\n".join(f"- {p}" for p in st.session_state["points"])
        st.download_button("⬇️ Download notes (.md)", notes, file_name="briefly_ai_notes.md")
    with c2:
        if st.button("🔊 Create spoken summary"):
            with st.spinner("Creating audio..."):
                try:
                    audio_path = make_audio(st.session_state["summary"])
                    st.audio(audio_path)
                    with open(audio_path, "rb") as f:
                        st.download_button("⬇️ Download audio (.mp3)", f, file_name="briefly_summary.mp3")
                except Exception as e:
                    st.error(f"Audio generation failed: {e}")
st.caption("Briefly AI • Academic prototype • Always verify important facts against the original article.")

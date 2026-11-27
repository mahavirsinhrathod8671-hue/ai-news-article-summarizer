# Briefly AI — Intelligent News & Article Summarizer

A Python desktop-style web app that converts long news articles into short summaries, key takeaways and spoken audio. It runs locally in a browser through Streamlit.

## Features
- Paste article text or fetch a public article from a URL.
- AI abstractive summarization using Hugging Face `sshleifer/distilbart-cnn-12-6`.
- Long-input chunking to handle articles larger than one model input.
- Five key takeaways extracted from the original article.
- Text-to-speech summary (MP3).
- Download summary notes as Markdown.
- Clear separation between article extraction, summarization and audio modules.

## Requirements
- Python 3.10–3.12 recommended
- Internet connection for the first model download and URL fetching
- 8 GB RAM recommended; CPU works but can be slow. A compatible GPU can improve speed.

## Run on Windows
```bash
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown in the terminal (usually http://localhost:8501).

## Run on macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```text
ai_news_summarizer/
├── app.py
├── summarizer.py
├── article_fetcher.py
├── voice.py
├── requirements.txt
├── README.md
├── .gitignore
└── docs/
    ├── Project_Report.pdf
    └── Project_Presentation.pptx
```

## How it works
1. User pastes text or enters a public article URL.
2. URL extractor downloads the page and extracts article text.
3. Text cleaner removes excess whitespace.
4. Long text is divided into word-based chunks.
5. DistilBART generates a summary for each chunk; summaries are combined.
6. A sentence-ranking method selects key takeaways from the source.
7. gTTS converts the summary into speech and the app offers downloads.

## Important limitations
- Some publishers block automated extraction, require login, or render content using JavaScript. Paste the article text if URL extraction fails.
- First model use downloads model files and requires internet access.
- The key-takeaway module ranks original sentences; it is not a fact checker.
- gTTS needs internet access.
- Summaries can omit nuance or make mistakes. Verify important facts with the original article.

## GitHub upload
Create a new **Public** repository named `ai-news-article-summarizer` on GitHub. Do not add a README/license there (this folder already has a README). In this folder run:
```bash
git init
git add .
git commit -m "Initial commit: Briefly AI article summarizer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ai-news-article-summarizer.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username. The final repository URL will be:
`https://github.com/YOUR-USERNAME/ai-news-article-summarizer`

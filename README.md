# 🧬 Fake News DNA Analyzer

A full-stack tool that analyzes articles and WhatsApp forwards for misinformation — going beyond simple headline-checking by extracting individual claims, cross-referencing them against real fact-check databases, and scoring the credibility of the source itself.

![App Screenshot](docs/Screenshot1.png)
![App Screenshot](docs/Screenshot2.png)
![App Screenshot](docs/Screenshot3.png)

## The Problem

Misinformation spreads fast on WhatsApp and social media in India, and most existing fact-checking tools only check headlines or exact-match text against a database. This project analyzes the **full article**, extracts individual factual claims using NLP, and cross-references each one against real, published fact-checks — combined with a source credibility check to produce one overall "Truth DNA" score.

## How It Works

```
React (frontend)
      ↓
Node.js / Express (backend gateway + MongoDB storage)
      ↓
Python / FastAPI (NLP microservice)
      ↓
Google Fact Check Tools API (real-time verification)
```

1. **Claim Extraction** — spaCy performs sentence segmentation, dependency parsing, and named entity recognition to identify which sentences in an article are actual checkable claims (vs. filler/spam text like "share this message").
2. **Claim Scoring** — each claim is scored 0–1 based on the presence of reporting verbs, named entities, and statistics, using a simple, fully explainable weighted formula (not a black-box model).
3. **Fact-Check Cross-Referencing** — the top-ranked claims are searched against the Google Fact Check Tools API, which aggregates verdicts from fact-checkers like AFP, Vishvas News, and BOOM.
4. **Source Credibility** — the article's source domain is checked against curated trusted/flagged source lists.
5. **Truth DNA Score** — all three signals are combined into one final score, using an **adaptive weighting algorithm**: when a real fact-check verdict is found, it's weighted most heavily (60%); when no verdict exists, the algorithm instead leans on source credibility (60%) rather than defaulting to a meaningless neutral score.

## Tech Stack

- **Frontend:** React (Vite)
- **Backend:** Node.js, Express
- **NLP Service:** Python, FastAPI, spaCy
- **Database:** MongoDB Atlas
- **External API:** Google Fact Check Tools API

## Running It Locally

**Prerequisites:** Python 3.10+, Node.js 18+, a MongoDB Atlas account, a Google Fact Check API key.

### 1. NLP Service (Python)
```bash
cd nlp-service
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python -m spacy download en_core_web_sm
# Create a .env file with: GOOGLE_FACT_CHECK_API_KEY=your_key_here
uvicorn app.main:app --reload --port 8001
```

### 2. Backend (Node.js)
```bash
cd backend
npm install
# Create a .env file with: MONGODB_URI=your_connection_string
node index.js
```

### 3. Frontend (React)
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173`.

## A Key Design Decision

Initial testing revealed a real flaw in the scoring formula: neutral, true news from trusted sources (e.g. routine RBI policy announcements) scored only ~60% ("Uncertain"), simply because fact-checkers had never bothered to verify unremarkable, true claims. The original formula treated "no fact-check found" as a flat neutral signal, regardless of source trust.

**Fix:** the scoring algorithm now adapts its weighting based on whether real fact-check evidence exists — leaning on source credibility when no direct verdict is available, rather than defaulting to an uninformative neutral score. This moved the same trusted-source test case from 60% to 70%, correctly reflecting genuine trustworthiness.

## Known Limitations

- Fact-check coverage depends entirely on the Google Fact Check Tools API's index — claims that haven't been explicitly fact-checked by a partner organization will show "not found," even if they're well-known myths.
- Source credibility currently relies on a manually curated list of trusted/flagged domains rather than a live, continuously updated database.
- The claim-extraction NLP pipeline is optimized for prose (articles, forwarded messages) and is not designed to meaningfully analyze non-prose content such as citation lists or link aggregations.

## Author

Sarthak Manjare — [GitHub](https://github.com/SarthakManjare20)
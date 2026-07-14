from fastapi import FastAPI
from app.claim_extractor import extract_claims
from app.fact_checker import get_best_verdict
from app.source_checker import get_source_credibility
from app.truth_dna import calculate_truth_dna

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello, the waiter is listening!"}


@app.post("/analyze")
def analyze(data: dict):
    article_text = data["text"]
    source_domain = data.get("source", "unknown")  # optional field

    claims = extract_claims(article_text)
    top_claims = claims[:3]

    for claim in top_claims:
        verdict = get_best_verdict(claim["sentence"])
        claim["fact_check"] = verdict

    source_credibility = get_source_credibility(source_domain)
    truth_dna = calculate_truth_dna(top_claims, source_credibility)

    return {
        "claims": top_claims,
        "source_credibility": source_credibility,
        "truth_dna": truth_dna,
    }
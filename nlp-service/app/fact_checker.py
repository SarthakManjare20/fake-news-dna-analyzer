import os
from dotenv import load_dotenv
import requests

load_dotenv()

API_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

FACT_CHECK_URL = "https://factchecktools.googleapis.com/v1alpha1/claims:search"


def search_fact_check(claim_text: str):
    params = {
        "query": claim_text,
        "key": API_KEY,
    }

    response = requests.get(FACT_CHECK_URL, params=params)
    data = response.json()

    return data

def get_best_verdict(claim_text: str):
    raw_result = search_fact_check(claim_text)

    # Google might find NO fact-checks for some claims - that's normal,
    # most claims haven't been checked yet. We handle that case first.
    if "claims" not in raw_result or len(raw_result["claims"]) == 0:
        return {
            "found": False,
            "verdict": None,
            "source": None,
            "url": None,
        }

    # Just take the FIRST result Google gives us - it's usually the
    # closest match to what we searched for.
    top_match = raw_result["claims"][0]
    review = top_match["claimReview"][0]

    return {
        "found": True,
        "matched_claim": top_match["text"],
        "verdict": review["textualRating"],
        "source": review["publisher"].get("name", review["publisher"].get("site")),
        "url": review["url"],
    }

if __name__ == "__main__":
    import json

    result = get_best_verdict("garlic cures cancer")
    print(json.dumps(result, indent=2))
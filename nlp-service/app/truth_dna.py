def convert_verdict_to_score(verdict_text: str) -> float:
    """
    Fact-checkers use words like 'False', 'True', 'Misleading' - but we
    need a NUMBER to do math with. This function converts their words
    into a 0-1 score.
    """
    if verdict_text is None:
        return 0.5  # no verdict found = we simply don't know, stay neutral

    verdict_lower = verdict_text.lower()

    if "false" in verdict_lower or "fake" in verdict_lower:
        return 0.0
    if "true" in verdict_lower and "half" not in verdict_lower:
        return 1.0
    if "misleading" in verdict_lower or "half" in verdict_lower:
        return 0.4

    return 0.5  # unrecognized wording, stay neutral rather than guess

def calculate_truth_dna(claims: list, source_credibility: dict) -> dict:
    if len(claims) > 0:
        avg_claim_score = sum(c["claim_score"] for c in claims) / len(claims)
    else:
        avg_claim_score = 0.5

    verdict_scores = []
    for c in claims:
        if c["fact_check"]["found"]:
            score = convert_verdict_to_score(c["fact_check"]["verdict"])
            verdict_scores.append(score)

    any_fact_check_found = len(verdict_scores) > 0

    if any_fact_check_found:
        avg_verdict_score = sum(verdict_scores) / len(verdict_scores)

        # We HAVE real fact-check evidence, so trust it heavily.
        # Source credibility still matters a little, but takes a back seat.
        final_score = (
            source_credibility["credibility_score"] * 0.2
            + avg_verdict_score * 0.6
            + avg_claim_score * 0.2
        )
    else:
        # NO fact-check evidence exists for these claims. Instead of
        # defaulting to a flat neutral 0.5, lean more heavily on source
        # credibility - a trusted source with no red flags should score
        # higher than a random unknown source with no red flags.
        final_score = (
            source_credibility["credibility_score"] * 0.6
            + avg_claim_score * 0.4
        )

    return {
        "truth_dna_score": round(final_score, 2),
        "breakdown": {
            "source_credibility": source_credibility["credibility_score"],
            "fact_check_verdict_avg": round(sum(verdict_scores) / len(verdict_scores), 2) if any_fact_check_found else None,
            "claim_quality_avg": round(avg_claim_score, 2),
            "fact_check_found": any_fact_check_found,
        },
    }

if __name__ == "__main__":
    import json

    # Pretend sample data, shaped like what your real API produces
    sample_claims = [
        {
            "sentence": "Garlic cures cancer",
            "claim_score": 0.5,
            "fact_check": {"found": True, "verdict": "False"},
        },
        {
            "sentence": "Doctors deny this",
            "claim_score": 0.8,
            "fact_check": {"found": False, "verdict": None},
        },
    ]

    sample_source = {"domain": "trueindiannews.com", "credibility_score": 0.1, "status": "flagged"}

    result = calculate_truth_dna(sample_claims, sample_source)
    print(json.dumps(result, indent=2))
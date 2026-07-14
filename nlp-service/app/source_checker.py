# Known trustworthy sources - real news organizations and fact-checkers.
# We store just the domain name (the "website address" part).
TRUSTED_SOURCES = {
    "bbc.com", "reuters.com", "apnews.com", "thehindu.com",
    "indianexpress.com", "ndtv.com", "altnews.in", "boomlive.in",
    "factcheck.afp.com", "vishvasnews.com", "thip.media",
}

# Known sources that have repeatedly been flagged for spreading
# misinformation. In a real production tool, this list would come
# from a proper database - for our project, a starter list is enough
# to demonstrate the concept.
UNTRUSTED_SOURCES = {
    "trueindiannews.com", "newsguru.in", "viralpatrika.com",
}


def get_source_credibility(source_domain: str) -> dict:
    domain = source_domain.lower().strip()

    if domain in TRUSTED_SOURCES:
        return {
            "domain": domain,
            "credibility_score": 0.9,
            "status": "trusted",
        }

    if domain in UNTRUSTED_SOURCES:
        return {
            "domain": domain,
            "credibility_score": 0.1,
            "status": "flagged",
        }

    return {
        "domain": domain,
        "credibility_score": 0.5,
        "status": "unknown",
    }

if __name__ == "__main__":
    import json

    print(json.dumps(get_source_credibility("bbc.com"), indent=2))
    print(json.dumps(get_source_credibility("trueindiannews.com"), indent=2))
    print(json.dumps(get_source_credibility("some-random-site.com"), indent=2))
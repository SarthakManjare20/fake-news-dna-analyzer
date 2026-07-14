import spacy

# Load the model once, when this file is first imported.
# We do NOT want to reload it every time we analyze an article -
# that would be slow. Loading once and reusing it is a real
# performance decision worth mentioning in interviews.
nlp = spacy.load("en_core_web_sm")


# Phrases that signal a sentence is a call-to-action, not a factual claim.
NOISE_PHRASES = [
    "forward this", "share this", "please share", "send to",
    "spread the word", "like and share", "subscribe", "click here",
]

CLAIM_VERBS = {
    "claim", "claims", "claimed", "allege", "alleges", "alleged",
    "say", "says", "said", "report", "reports", "reported",
    "reveal", "reveals", "revealed", "prove", "proves", "proved",
    "confirm", "confirms", "confirmed", "cure", "cures", "cured",
    "cause", "causes", "caused", "deny", "denies", "denied",
    "warn", "warns", "warned", "announce", "announces", "announced",
}


def has_claim_verb(sentence_doc) -> bool:
    lemmas = {token.lemma_.lower() for token in sentence_doc}
    return len(lemmas & CLAIM_VERBS) > 0


def is_noise_sentence(sentence_text: str) -> bool:
    lowered = sentence_text.lower()
    return any(phrase in lowered for phrase in NOISE_PHRASES)


def extract_entities(sentence_doc):
    return [
        {"text": ent.text, "label": ent.label_}
        for ent in sentence_doc.ents
    ]

def score_claim_worthiness(sentence_text: str, entities: list, has_verb: bool) -> float:
    score = 0.0

    if has_verb:
        score += 0.4

    if entities:
        score += 0.3

    numeric_labels = {"PERCENT", "CARDINAL", "MONEY", "DATE", "QUANTITY"}
    if any(ent["label"] in numeric_labels for ent in entities):
        score += 0.2

    word_count = len(sentence_text.split())
    if 6 <= word_count <= 40:
        score += 0.1

    return round(score, 2)


def extract_claims(article_text: str, min_score: float = 0.3):
    doc = nlp(article_text)
    claims = []

    for sentence in doc.sents:
        sentence_text = sentence.text.strip()

        if len(sentence_text) < 10 or is_noise_sentence(sentence_text):
            continue

        sentence_doc = sentence.as_doc()
        entities = extract_entities(sentence_doc)
        claim_verb_found = has_claim_verb(sentence_doc)
        score = score_claim_worthiness(sentence_text, entities, claim_verb_found)

        if score >= min_score:
            claims.append({
                "sentence": sentence_text,
                "entities": entities,
                "has_claim_verb": claim_verb_found,
                "claim_score": score,
            })

    claims.sort(key=lambda c: c["claim_score"], reverse=True)
    return claims

if __name__ == "__main__":
    import json

    sample = "A viral post claims garlic cures cancer. Doctors at AIIMS Delhi have denied this. Please share this message."
    result = extract_claims(sample)
    print(json.dumps(result, indent=2))
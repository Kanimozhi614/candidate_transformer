# src/merger/confidence.py

SOURCE_CONFIDENCE = {
    "recruiter.csv": 0.95,
    "resume.pdf": 0.90
}


def calculate_overall_confidence(provenance):

    scores = []

    for item in provenance:

        source = item["source"]

        scores.append(
            SOURCE_CONFIDENCE.get(
                source,
                0.50
            )
        )

    if not scores:
        return 0

    return round(
        sum(scores) / len(scores),
        2
    )
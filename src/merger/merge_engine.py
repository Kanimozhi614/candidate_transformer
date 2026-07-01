from src.merger.confidence import (
    calculate_overall_confidence
)
def merge_candidate(csv_record, resume_record):

    merged = {}

    provenance = []

    # FULL NAME

    if resume_record.get("full_name"):

        merged["full_name"] = resume_record["full_name"]

        provenance.append({
            "field": "full_name",
            "source": "resume.txt",
            "method": "first_line_extraction"
        })

    else:

        merged["full_name"] = csv_record.get("name")

        provenance.append({
            "field": "full_name",
            "source": "recruiter.csv",
            "method": "direct_field_mapping"
        })

    # EMAILS

    merged["emails"] = list(
        set(
            [csv_record.get("email")] +
            resume_record.get("emails", [])
        )
    )

    provenance.append({
        "field": "emails",
        "source": "recruiter.csv",
        "method": "direct_field_mapping"
    })

    provenance.append({
        "field": "emails",
        "source": "resume.txt",
        "method": "regex_email_extraction"
    })

    # PHONES

    merged["phones"] = resume_record.get(
        "phones",
        []
    )

    provenance.append({
        "field": "phones",
        "source": "resume.txt",
        "method": "regex_phone_extraction"
    })

    # SKILLS

    merged["skills"] = resume_record.get(
        "skills",
        []
    )

    provenance.append({
        "field": "skills",
        "source": "resume.txt",
        "method": "keyword_skill_extraction"
    })

    merged["current_company"] = csv_record.get(
        "current_company"
    )

    provenance.append({
        "field": "current_company",
        "source": "recruiter.csv",
        "method": "direct_field_mapping"
    })

    merged["provenance"] = provenance
    merged["overall_confidence"] = (
    calculate_overall_confidence()
)
    return merged
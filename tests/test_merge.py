from src.merger.merge_engine import (
    merge_candidate
)


def test_merge():

    csv_data = {

        "name": "Kanimozhi",

        "email": "a@gmail.com",

        "current_company": "ABC"
    }

    resume_data = {

        "full_name": "Kanimozhi C",

        "emails": ["b@gmail.com"],

        "skills": ["Java"]
    }

    result = merge_candidate(
        csv_data,
        resume_data
    )

    assert (
        result["full_name"]
        ==
        "Kanimozhi C"
    )
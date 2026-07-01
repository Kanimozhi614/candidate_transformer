# main.py

import json
import argparse

from src.parsers.csv_parser import parse_csv
from src.parsers.resume_parser import parse_resume

from src.normalizers.normalize_profile import (
    normalize_resume_data
)

from src.merger.merge_engine import (
    merge_candidate
)

from src.projection.projector import (
    load_config,
    project_profile
)

from src.validation.schema_validator import (
    validate_profile
)


def main():

    # -----------------------------
    # CLI Arguments
    # -----------------------------

    parser = argparse.ArgumentParser(
        description="Multi-Source Candidate Data Transformer"
    )

    parser.add_argument(
        "--csv",
        required=True,
        help="Path to recruiter CSV"
    )

    parser.add_argument(
        "--resume",
        required=True,
        help="Path to resume file"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path to config JSON"
    )

    args = parser.parse_args()

    print("\n=================================")
    print("Candidate Transformer Started")
    print("=================================\n")

    # -----------------------------
    # Parse Sources
    # -----------------------------

    csv_data = parse_csv(args.csv)

    resume_data = parse_resume(args.resume)

    print("✓ Sources Parsed Successfully")

    # -----------------------------
    # Normalize
    # -----------------------------

    normalized_resume = normalize_resume_data(
        resume_data
    )

    print("✓ Resume Normalized")

    # -----------------------------
    # Merge
    # -----------------------------

    merged_profile = merge_candidate(
        csv_data[0],
        normalized_resume
    )

    print("✓ Candidate Profile Merged")

    print("\n===== CANONICAL PROFILE =====\n")
    print(
        json.dumps(
            merged_profile,
            indent=4
        )
    )

    # -----------------------------
    # Load Config
    # -----------------------------

    config = load_config(
        args.config
    )

    print("\n✓ Config Loaded")

    # -----------------------------
    # Projection Layer
    # -----------------------------

    projected_output = project_profile(
        merged_profile,
        config
    )

    print("\n===== PROJECTED OUTPUT =====\n")

    print(
        json.dumps(
            projected_output,
            indent=4
        )
    )

    # -----------------------------
    # Validation
    # -----------------------------

    validate_profile(
        projected_output
    )

    print("\n✓ Validation Successful")

    # -----------------------------
    # Save Output
    # -----------------------------

    output_file = (
        "output/final_profile.json"
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            projected_output,
            file,
            indent=4
        )

    print(
        f"\n✓ Output saved to {output_file}"
    )

    print("\n=================================")
    print("Pipeline Completed Successfully")
    print("=================================\n")


if __name__ == "__main__":
    main()
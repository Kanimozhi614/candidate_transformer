# Multi-Source Candidate Data Transformer

## Overview

Transforms candidate information from multiple structured and unstructured sources into a canonical profile.

## Sources

Structured:
- Recruiter CSV

Unstructured:
- Resume PDF

## Features

- Extraction
- Normalization
- Deduplication
- Conflict Resolution
- Confidence Scoring
- Provenance Tracking
- Runtime Configurable Output
- JSON Validation

## Run

python main.py --csv input/recruiter.csv --resume input/resume.pdf --config input/config.json

## Output

output/final_profile.json
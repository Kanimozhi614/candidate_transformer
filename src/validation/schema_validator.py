# src/validation/schema_validator.py

from jsonschema import validate


PROFILE_SCHEMA = {

    "type": "object",

    "properties": {

        "full_name": {
            "type": ["string", "null"]
        },

        "primary_email": {
            "type": ["string", "null"]
        },

        "phone": {
            "type": ["string", "null"]
        },

        "overall_confidence": {
            "type": ["number", "null"]
        }
    }
}
def validate_profile(profile):

    validate(
        instance=profile,
        schema=PROFILE_SCHEMA
    )

    return True
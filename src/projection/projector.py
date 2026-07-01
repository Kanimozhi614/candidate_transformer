# src/projection/projector.py

import json


def load_config(path):
    """
    Load projection config from JSON file
    """
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_value(profile, source_path):
    """
    Supports:
    full_name
    emails[0]
    phones[0]
    """

    if not source_path:
        return None

    # Handle array indexing
    if "[" in source_path and "]" in source_path:

        field = source_path.split("[")[0]

        try:
            index = int(
                source_path.split("[")[1]
                .replace("]", "")
            )
        except ValueError:
            return None

        values = profile.get(field, [])

        if isinstance(values, list) and index < len(values):
            return values[index]

        return None

    return profile.get(source_path)


def handle_missing(output_name, config):
    """
    Apply missing value policy
    """

    policy = config.get("on_missing", "null")

    if policy == "null":
        return True, None

    elif policy == "omit":
        return False, None

    elif policy == "error":
        raise ValueError(
            f"Required field '{output_name}' is missing"
        )

    return True, None


def project_profile(profile, config):
    """
    Transform canonical profile into
    runtime-configured output schema
    """

    projected = {}

    fields = config.get("fields", [])

    for field in fields:

        output_name = field["path"]

        source_name = field.get(
            "from",
            output_name
        )

        value = get_value(
            profile,
            source_name
        )

        # Missing value handling
        if value is None:

            include_field, replacement = handle_missing(
                output_name,
                config
            )

            if include_field:
                projected[output_name] = replacement

            continue

        projected[output_name] = value

    # Optional confidence
    if config.get("include_confidence", False):

        projected["overall_confidence"] = profile.get(
            "overall_confidence"
        )

    # Optional provenance
    if config.get("include_provenance", False):

        projected["provenance"] = profile.get(
            "provenance",
            []
        )

    return projected
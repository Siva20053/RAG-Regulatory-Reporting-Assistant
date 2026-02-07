def validate_response(parsed_json):

    if "error" in parsed_json:
        return "AI response parsing failed."

    missing = parsed_json.get("missing_fields", [])

    if missing:
        return f"Report may be incomplete. Missing fields: {missing}"

    return "Report looks complete."

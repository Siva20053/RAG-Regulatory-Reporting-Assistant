import json
import re

def clean_json(response):

    if isinstance(response, list):
        if response and isinstance(response[0], dict) and "text" in response[0]:
            text = response[0]["text"]
        else:
            text = " ".join(str(item) for item in response)
    else:
        text = str(response)

    # Remove markdown
    text = re.sub(r"```json\s*|\s*```", "", text).strip()

    # Extract JSON body
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        text = match.group(0)

    if not text:
        return {"error": "Empty LLM response"}

    try:
        return json.loads(text)

    except json.JSONDecodeError:
        return {
            "error": "Invalid JSON from LLM",
            "raw_output": text[:500]
        }

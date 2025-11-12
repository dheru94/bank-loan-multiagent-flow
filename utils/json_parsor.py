import json
import re

def safe_json_parse(raw_output: str):
    """Parse JSON from model output even if wrapped in markdown fences."""
    try:
        # Remove markdown fences like ```json ... ```
        cleaned = re.sub(r"^```json|```$", "", raw_output.strip(), flags=re.MULTILINE).strip()
        cleaned = re.sub(r"^```|```$", "", cleaned.strip(), flags=re.MULTILINE).strip()
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw_output": raw_output}

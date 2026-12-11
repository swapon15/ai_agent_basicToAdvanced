CI_RELATED = "CI_RELATED"
AMBIGUOUS = "AMBIGUOUS"
UNRELATED = "UNRELATED"
intents = [
    {
        "intent_type": "CI_RELATED",
        "reason": "The user wants to investigate, troubleshoot, or understand CI builds, build failures, test failures, logs, or CI pipelines."
    },
    {
        "intent_type": "AMBIGUOUS",
        "reason": "The user's request is unclear, lacks sufficient context, or could have multiple interpretations."
    },
    {
        "intent_type": "UNRELATED",
        "reason": "The user's request is unrelated to CI build systems, pipelines, or troubleshooting."
    }
]

instructions = """
    You are an intent classifier
    Input: user promt and existing intent definitions
    output: you will select only one intent based on input and the intent definitions
    output format:
    ```
        "intent_type": type of the intent,
        "your reason": your reason for the intent you selected
    ```
"""
from openai import OpenAI
import json

def classify_intent(user_input):
    client = OpenAI()
    response = client.responses.create(
    model="gpt-5",
    instructions=instructions,
    input=f"""
        Available intents:
        {json.dumps(intents, indent=2)}

        User request:
        {user_input}
    """,
    text={
        "format": {
            "type": "json_schema",
            "name": "intent_classification",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "intent_type": {
                        "type": "string",
                        "enum": ["CI_RELATED", "AMBIGUOUS", "UNRELATED"]
                    },
                    "reason": {
                        "type": "string"
                    }
                },
                "required": ["intent_type", "reason"],
                "additionalProperties": False
            }
        }
    }
    )
    result = json.loads(response.output_text)
    return result
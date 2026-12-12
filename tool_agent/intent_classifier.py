from openai import OpenAI
import json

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
# The answer of this AI call would be used by the caller to understand the intent and take action based on the selected intent
# Hence, using json_schema is a good choice here to get the response
# https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=responses#structured-outputs-vs-json-mode
# see the last row of the table
text = {
        "format": {
        "type": "json_schema",
        "name": "intent_classification",
        "strict": True,
        "schema": {
        "type": "object",
        "properties": {
            "intent": {
                "type": "string",
                "enum": ["CI_RELATED", "AMBIGUOUS", "UNRELATED"]
            },
            "reason": {
                "type": "string"
            }
        },
        "required": ["intent", "reason"],
        "additionalProperties": False
        }
    }
}

instructions = """
    You are an intent classifier. Classify the user's message into one of three categories:
    - CI_RELATED: Questions about continuous integration, build pipelines, or automated testing.
    - AMBIGUOUS: Queries that lack enough context to determine intent.
    - UNRELATED: Topics outside of CI/CD and software builds.
    Provide a brief reason for your choice.
    """

def classify_intent(user_input):
    client = OpenAI()
    response = client.responses.create(
        model = "gpt-6.2-sol",
        instructions = instructions,
        input = f"""
            Available intents: {json.dumps(intents, indent=2)} and  
            User request:{user_input}
        """,
        text = text
    )
    result = json.loads(response.output_text)
    print("****Selection of INTENT and its REASONING by the model****")
    print(f"Selected intent {result['intent']}")
    print(f"Reason for selection: {result['reason']}")

    return result
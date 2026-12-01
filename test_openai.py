
from openai import OpenAI

# Initialize the client
client = OpenAI()

# Send a request
response = client.responses.create(
    model="gpt-5.5",
    input="Explain what an AI agent is in two sentences."
)

# Print the response
print(response.output_text)

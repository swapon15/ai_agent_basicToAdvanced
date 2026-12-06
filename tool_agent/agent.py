
# 1. Define tools
import re
from tool_registry import tool_registry
import json
from openai import OpenAI

# Tool execution (note tool register is separate from tool execution)
def execute_tool(tool_name, params):
    tool = tool_registry.get(tool_name)
    if tool is None:
        return "No tool found"
    return tool.execute(params)

# 2. Define the agent

def agent(user_prompt):

    print("Prompt:", user_prompt)
    prompt = user_prompt.lower()

    # Decide which tool to use
    available_tools = [
        tool.get_definition()
        for tool in tool_registry.values()
    ]
    # Initialize the client
    client = OpenAI()

    # Send a request
    response = client.responses.create(
        model="gpt-5.5",
        input=user_prompt,
        tools=available_tools,
        tool_choice="auto"
    )
    tool_call = response.output[0]
    params = json.loads(tool_call.arguments)
    result = execute_tool(tool_call.name, params)

    print (f"Tool result:", result)
    return (f"Agent answer: {result}")


# # 5. Run the agent

prompt = "Weather in Boston?"
print(agent(prompt))

prompt = "What is 45 multiply 56?"
print(agent(prompt))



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

    tool_call = next(
        (item for item in response.output
        if item.type == "function_call"),
        None
    )

    if tool_call is None:
        return response.output_text
    
    params = json.loads(tool_call.arguments)
    result = execute_tool(tool_call.name, params)

    print("Tool name:", tool_call.name)
    print("Tool call ID:", tool_call.call_id)
    print("Arguments:", tool_call.arguments)
    print("Tool result:", result)

    call_id = tool_call.call_id
    result_back = {
        "type" : "function_call_output",
        "call_id": call_id,
        "output": str(result)
    }

    final_response = client.responses.create(
        model="gpt-5.5",
        previous_response_id=response.id,
        input=[result_back],
        tools=available_tools
    )

    return (final_response.output_text)


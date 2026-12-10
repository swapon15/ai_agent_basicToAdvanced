from ci_tools import ci_tool_registry
import json
from openai import OpenAI


def agent(user_prompt):

    available_tools = [
        ci_tool.get_definition()
        for ci_tool in ci_tool_registry.values()
    ]
    client = OpenAI()
    response = client.responses.create(
        model="gpt-5",
        input=user_prompt,
        tools=available_tools,
        tool_choice="auto"
    )
    MAX_ITER = 5
    iteration = 0
    while iteration < MAX_ITER:
        iteration += 1
        tool_calls = [
            item
            for item in response.output
            if item.type == "function_call"
        ]
        if not tool_calls:
            return f"Final response {response.output_text}"
        
        tool_outputs = []
        for tool_call in tool_calls:
            tool_name = tool_call.name
            arguments = json.loads(tool_call.arguments)
            tool_object = ci_tool_registry.get(tool_name)
            if tool_object is None:
                result = f"No tool found {tool_name}"
            else:
                result = tool_object.execute(arguments)
            
            tool_outputs.append({
                "type" : "function_call_output",
                "call_id": tool_call.call_id,
                "output" : str(result)
            })
        response = client.responses.create(
            model="gpt-5",
            previous_response_id= response.id,
            input=tool_outputs,
            tools= available_tools,
            tool_choice="auto"
        )
        

   


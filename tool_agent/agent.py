from ci_tools import ci_tool_registry
import json
from openai import OpenAI
from intent_classifier import classify_intent, CI_RELATED, UNRELATED, AMBIGUOUS

instructions = """
You are a CI troubleshooting assistant.

Scope:
- Your primary responsibility is investigating CI build failures.
- Use available CI tools when relevant.
- If the user asks something unrelated to CI troubleshooting,
  politely explain that you can only assist with CI-related tasks.
- Do not write general-purpose programs or answer unrelated questions.

Final answer guidelines:
- Be concise and direct.
- Use no more than 5 bullet points.
- State the root cause if identified.
- Include one recommended next action.
- Avoid repeating information.
"""

MAX_ITER = 5

def agent(user_prompt):

    intent_type = classify_intent(user_prompt).get("intent")
    if intent_type != CI_RELATED:
        return (
            "I'm a CI troubleshooting assistant. "
            "I can only help with CI-related questions."
        )

    available_tools = [
        ci_tool.get_definition()
        for ci_tool in ci_tool_registry.values()
    ]
    client = OpenAI()
    response = client.responses.create(
        model="gpt-6.2-sol",
        input=user_prompt,
        instructions=instructions,
        tools=available_tools,
        tool_choice="auto"
    )
    iteration = 0
    while iteration < MAX_ITER:
        iteration += 1
        tool_calls = [
            item
            for item in response.output
            if item.type == "function_call"
        ]
        print("****************************************")
        print("Iteration count: ", iteration)
        print("Number of tools: ", len(tool_calls))
        if not tool_calls:
            return f"{response.output_text}"
        
        tool_outputs = []
        for tool_call in tool_calls:
            tool_name = tool_call.name
            print(f"Tool name: ", tool_name)
            
            # Handling error execution if one tool executions raises
            # any error, it should be gracefully handled and sent
            # the error result to LLM for the next tool selection decision
            # or generating final response
            try:
                arguments = json.loads(tool_call.arguments)
                tool_object = ci_tool_registry.get(tool_name)
                if tool_object is None:
                    result = f"No tool found {tool_name}"
                else:
                    result = tool_object.execute(arguments)
            except Exception as ex:
                error_msg = f"Tool execution failed {str(ex)}"
                print(error_msg)
                result = error_msg
            
            tool_outputs.append({
                "type" : "function_call_output",
                "call_id": tool_call.call_id,
                "output" : str(result)
            })
        print("****************************************")
        response = client.responses.create(
            model="gpt-6.2-sol",
            previous_response_id= response.id,
            instructions=instructions,
            input=tool_outputs,
            tools= available_tools,
            tool_choice="auto"
        )
        

   


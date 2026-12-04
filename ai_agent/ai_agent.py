
# 1. Define tools
import re
from Tools import tool_registry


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
    if "multiply" in prompt:
        numbers = [int(txt) for txt in re.findall("-?\d+", user_prompt)]
        if len(numbers) == 2:
            a, b = map(int, numbers)
            result = execute_tool('calculator', {"a": 19, "b": 10})
        else:
            print("Please enter two numbers")
            return

    elif "weather" in prompt:
        us_cities = set(['boston', 'nyc', 'orlando', 'austin'])
        words = re.findall("[a-zA-Z]+", prompt)
        query_city = [word for word in words if word in us_cities]
        result = execute_tool('get_weather', {'city': "".join(query_city)})

    else:
        result = execute_tool('unknown', {})

    # 3. Observe the result
    print("Tool result:", result)

    # 4. Return final answer
    return f"Agent answer: {result}"


# # 5. Run the agent

prompt = "Multiply 19 by 64"
print(agent(prompt))
print("***************************")
prompt = "Weather in Boston?"
print(agent(prompt))


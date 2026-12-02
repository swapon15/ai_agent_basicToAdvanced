
# 1. Define tools

def calculator(a, b):
    # this is simulated calculator for multiplication
    return a * b


def get_weather(city):
    # this is a simulated weather tool for now
    weather = {
        "nyc": "Sunny, 42F",
        "boston": "Windy, 30F",
        "orlando": "Sunny, 60F",
        "austin": "Sunny, 65F"
    }

    return weather.get(city.lower(), "City not found.")

# Register tools
available_tools = {
    'calculator': calculator,
    'get_weather': get_weather
}

# Tool execution (note tool register is separate from tool execution - registry pattern)
def execute_tool(tool_name, params):
    tool_function = available_tools.get(tool_name)
    if tool_function is None:
        return "Unknown tool"
    return tool_function(**params)
    

# 2. Define the agent

def agent(user_prompt):

    print("Prompt:", user_prompt)

    # Decide which tool to use
    if "multiply" in user_prompt.lower():
        # Parameter is hardcoded for now
        # TODO - Extract hard coded parameter using Python regex or string function - no LLM yet
        result = execute_tool('calculator', {'a':25, 'b': 48})

    elif "city" in user_prompt.lower():
        #Parameter is hardcoded for now
        # TODO - Extract hard coded parameter using Python regex or string function - no LLM yet
        result = execute_tool('get_weather', {'city': 'Boston'})

    else:
        result = execute_tool('unknown', {})

    # 3. Observe the result
    print("Tool result:", result)

    # 4. Return final answer
    return f"Agent answer: {result}"


# # 5. Run the agent

print(agent("Multiply 25 by 48"))
print("***************************")
print(agent("Tell me the weather of Boston city"))
print("***************************")
print(agent("Hello, rule_based agent"))

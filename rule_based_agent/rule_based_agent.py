
# 1. Define tools
import re
from types import SimpleNamespace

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

# Register tools - registry pattern
available_tools = {
    'calculator': calculator,
    'get_weather': get_weather
}

# Tool execution (note tool register is separate from tool execution)
def execute_tool(tool_name, params):
    tool_function = available_tools.get(tool_name)
    if tool_function is None:
        return "No suitable tool"
    return tool_function(**params)
    

# 2. Define the agent

def agent(user_prompt):

    print("Prompt:", user_prompt)
    prompt = user_prompt.lower()

    # Decide which tool to use
    if "multiply" in prompt:
        numbers = [int(txt) for txt in re.findall("-?\d+", user_prompt)]
        if len(numbers) == 2:
            a, b = map(int, numbers)
            result = execute_tool('calculator', {'a':a, 'b':b})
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


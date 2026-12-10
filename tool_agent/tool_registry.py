from tools import Tool

# Defining each of the tool
def calculator(a, b):
    return a * b

def get_weather(city):
    weather = {
        "nyc": "Sunny, 42F",
        "boston": "Windy, 30F",
        "orlando": "Sunny, 60F",
        "austin": "Sunny, 65F"
    }
    return weather.get(city.lower(), "City not found.")

# Registering each of the tool

synthectic_tool_registry = {}
synthectic_tool_registry["calculator"] = Tool(
    name="calculator",
    description="Multiply two numbers",
    function=calculator,
    parameters={
        "a": "number",
        "b": "number"
    },
    required=["a", "b"]
)

synthectic_tool_registry["get_weather"] = Tool(
    name="get_weather",
        description="Weather of a city",
        function=get_weather,
        parameters={
            "city": "string"
        },
        required=["city"]
)
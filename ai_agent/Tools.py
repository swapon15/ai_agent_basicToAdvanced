
class Tool:
    def __init__(
        self,
        name,
        description,
        function,
        parameters,
        required=None
    ):
        self.name = name
        self.description = description
        self.function = function
        self.parameters = parameters
        self.required = required or []

    def execute(self, params):
        missing = [
            param 
            for param in self.required
            if param not in params
        ]
        if missing:
            return f"missing required parameter {missing}"

        unexpected = [
            param 
            for param in params
            if param not in self.parameters
        ]
        if unexpected:
            return f"Unexpected parameters {unexpected}"
        
        return self.function(**params)

    def get_definition(self):
        return {
            "name": self.name,
            "description": self.description,
            "parameters": self.parameters,
            "required": self.required
        }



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

tool_registry = {}

tool_registry["calculator"] = Tool(
    name="calculator",
    description="Multiply two numbers",
    function=calculator,
    parameters={
        "a": "number",
        "b": "number"
    },
    required=["a", "b"]
)

tool_registry["get_weather"] = Tool(
    name="get_weather",
        description="Weather of a city",
        function=get_weather,
        parameters={
            "city": "string"
        },
        required=["city"]
)
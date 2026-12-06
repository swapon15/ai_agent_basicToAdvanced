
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


    # tool definition for LLM tool call
    def get_definition(self):
        properties = {
            name: {"type": param_type}
            for name, param_type in self.parameters.items()
        }

        return {
            "type": "function",
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": self.required,
                "additionalProperties": False
            },
            "strict": True
        }



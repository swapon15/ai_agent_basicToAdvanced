
# 1. Define tools

def calculator(a, b):
    return a * b


def search_knowledge(query):
    knowledge = {
        "python": "Python is a programming language.",
        "agent": "An AI agent uses tools to accomplish goals."
    }

    return knowledge.get(query.lower(), "Information not found.")


# 2. Define the agent

def agent(user_prompt):

    print("Prompt:", user_prompt)

    # Decide which tool to use
    if "multiply" in user_prompt.lower():
        result = calculator(25, 48)

    elif "python" in user_prompt.lower():
        result = search_knowledge("python")

    else:
        result = "I don't know which tool to use."

    # 3. Observe the result
    print("Tool result:", result)

    # 4. Return final answer
    return f"Agent answer: {result}"


# 5. Run the agent

print(agent("Multiply 25 by 48"))
print("***************************")
print(agent("Tell me about Python"))
print("***************************")
print(agent("Hello, rule_based agent"))

from agent import agent

def main():
    prompt = input("Please enter your prompt:")
    print(f"Final response: {agent(prompt)}")

if __name__ == "__main__":
    main()

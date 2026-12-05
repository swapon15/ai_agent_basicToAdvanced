# Two types of agents are available in this repository:
### Rule based agent
 - A simple program that defines a rule-based agent that receives a user prompt and decides which tool to use based on predefined rules. 
 - The program then executes the selected tool call, generates the result, and the agent uses the result to respond to the user.
 - How to run?  
    - python3 rule_based_agent/rule_based_agent.py

### LLM-powered agent
 - Refactor the rule-based agent to use a more flexible structure for rules (e.g., a dictionary)
 - Tool registration and metadata management to be compatible with OpenAI API tool call format.
 - introduce OpenAI API to decide which tool to use based on the user prompt.
 - How to run?  
    - set OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
    - python3 ai_agent/ai_agent.py 


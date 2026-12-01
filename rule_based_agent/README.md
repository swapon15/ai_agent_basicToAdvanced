## Rule based agent

This simple program defines a rule-based agent that receives a user prompt and decides which tool to use. The program then executes the selected tool call, and the agent uses the result to respond to the user.

### Example of a rule-based agent
- **Prompt**: Multiply 25 by 48
- **Agent decides** to use the **calculator** tool based on the prompt.
- **Result**: 1200
- **Agent response**: The result of multiplying 25 by 48 is 1200.  

### Agent loop: 
- User Prompt -> Agent decides which tool to use -> Tool call -> Result -> Repeat if necessary

### Limitations:
 - Agent decides based on if-elif-else statements.
 - Agent can only use the tools defined in the program.

### Difference between a rule-based agent and an LLM-powered agent

| Component | Rule based agent | LLM-powered agent |
| :--- | :--- | :--- |
| **Prompt** | User input | User input |
| **Decision** | Python rules | LLM |
| **Tools** | Python functions | Python functions/APIs |
| **Observation** | Tool output | Tool output |
| **Next action** | Hardcoded | LLM decides |
| **Memory** | Optional | Optional |

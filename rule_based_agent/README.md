## Rule based agent

This simple program defines a rule-based agent that receives a user prompt and decides which tool to use based on predefined rules. The program then executes the selected tool call, generates the result, and the agent uses the result to respond to the user.

### Example of a rule-based agent
- **Prompt**: Multiply 25 by 48
- **Agent decides** to use the **calculator** tool based on predefined rules.
- **Result**: 1200
- **Agent response**: The result of multiplying 25 by 48 is 1200.  

### Workflow of the rule-based agent: 
- User Prompt -> Rule based decision -> Tool selection -> Tool Execution -> Result -> Agent Response

### Limitations:
 - Agent decides based on if-elif-else statements.
 - Agent can only use the tools defined in the program.
 - Adding new tools requiires the program to modify 
    (write new tools, add elif block)
 - Agent can't generalize beyond the rules defined in the program.

### Difference between a rule-based agent and an LLM-powered agent

| Component | Rule based agent | LLM-powered agent |
| :--- | :--- | :--- |
| **Prompt** | User input | User input |
| **Decision** | Python rules | LLM |
| **Tools** | Python functions | Python functions/APIs |
| **Observation** | Tool output | Tool output |
| **Next action** | Hardcoded | LLM decides |
| **Memory** | Optional | Optional |

### Next steps:
- **Refactor** the agent to use a more flexible structure for rules (e.g., a dictionary) instead of hardcoded if-elif-else statements.
- **Introduct OpenAI API** 
   - **to decide** which tool to use based on the user prompt
   - **to decide** the next action based on the tool output

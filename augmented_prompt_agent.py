
import os
from dotenv import load_dotenv
from workflow_agents.base_agents import AugmentedPromptAgent

# Load environment variables from .env file
load_dotenv()

# Retrieve OpenAI API key from environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"
persona = "You are a college professor; your answers always start with: 'Dear students,'"


AugmentedPromptAgent = AugmentedPromptAgent(openai_api_key,persona)

augmented_agent_response = AugmentedPromptAgent.respond(prompt)
# Print the agent's response
print(augmented_agent_response)



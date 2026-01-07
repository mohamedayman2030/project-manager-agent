# agentic_workflow.py



import sys, os
from dotenv import load_dotenv

from workflow_agents.base_agents import ActionPlanningAgent, KnowledgeAugmentedPromptAgent, EvaluationAgent, RoutingAgent


load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
# load the product spec

file_path = os.path.join(os.path.dirname(__file__), "Product-Spec-Email-Router.txt")
with open(file_path,"r",encoding="utf-8") as f:
    product_spec = f.read()
# Instantiate all the agents

# Action Planning Agent
knowledge_action_planning = (
        "Stories are defined from a product spec by identifying a "
    "persona, an action, and a desired outcome for each story. "
    "Each story represents a specific functionality of the product "
    "described in the specification. \n"
    "Features are defined by grouping related user stories. \n"
    "Tasks are defined for each story and represent the engineering "
    "work required to develop the product. \n"
    "A development Plan for a product contains all these components"
)

action_planning_agent = ActionPlanningAgent(openai_api_key,knowledge_action_planning)
# Product Manager - Knowledge Augmented Prompt Agent
persona_product_manager = "You are a Product Manager, you are responsible for defining the user stories for a product."
knowledge_product_manager = (
    f"""
    Stories are defined by writing sentences with a persona, an action, and a desired outcome.
    The sentences always start with: As a
    Write several stories for the product spec below, where the personas are the different users of the product.
    {product_spec}
    """
)

product_manager_knowledge_agent=KnowledgeAugmentedPromptAgent(openai_api_key,persona_product_manager,knowledge_product_manager)
# Product Manager - Evaluation Agent
# The evaluation_criteria should specify the expected structure for user stories (e.g., "As a [type of user], I want [an action or feature] so that [benefit/value].").
pm_evaluator_persona= "You are an evaluation agent that checks the answers of other worker agents."
pm_evaluation_criteria= "the expected user story structure is 'As a [type of user], I want [an action or feature] so that [benefit/value].'"
product_manager_evaluation_agent = EvaluationAgent(openai_api_key,pm_evaluator_persona,pm_evaluation_criteria,product_manager_knowledge_agent,max_interactions=5)
# Program Manager - Knowledge Augmented Prompt Agent
persona_program_manager = "You are a Program Manager, you are responsible for defining the features for a product."
knowledge_program_manager = "Features of a product are defined by organizing similar user stories into cohesive groups."
# Instantiate a program_manager_knowledge_agent using 'persona_program_manager' and 'knowledge_program_manager'

program_manager_knowledge_agent=KnowledgeAugmentedPromptAgent(openai_api_key,persona_program_manager,knowledge_program_manager)

# Program Manager - Evaluation Agent
persona_program_manager_eval = "You are an evaluation agent that checks the answers of other worker agents."


program_manager_criteria = """
"The answer should be product features that follow the following structure:
"Feature Name: A clear, concise title that identifies the capability\n
Description: A brief explanation of what the feature does and its purpose\n
Key Functionality: The specific capabilities or actions the feature provides\n
User Benefit: How this feature creates value for the user
"""
program_manager_evaluation_agent= EvaluationAgent(openai_api_key,persona_program_manager_eval,program_manager_criteria,program_manager_knowledge_agent,max_interactions=5)
# Development Engineer - Knowledge Augmented Prompt Agent
persona_dev_engineer = "You are a Development Engineer, you are responsible for defining the development tasks for a product."
knowledge_dev_engineer = "Development tasks are defined by identifying what needs to be built to implement each user story."
# Instantiate a development_engineer_knowledge_agent using 'persona_dev_engineer' and 'knowledge_dev_engineer'

development_engineer_knowledge_agent=KnowledgeAugmentedPromptAgent(openai_api_key,persona_dev_engineer,knowledge_dev_engineer)
# Development Engineer - Evaluation Agent
persona_dev_engineer_eval = "You are an evaluation agent that checks the answers of other worker agents."


development_engineer_evaluation_criteria= """
The answer should be tasks following this exact structure: 
Task ID: A unique identifier for tracking purposes\n
Task Title: Brief description of the specific development work\n
Related User Story: Reference to the parent user story\n
Description: Detailed explanation of the technical work required\n
Acceptance Criteria: Specific requirements that must be met for completion\n"
Estimated Effort: Time or complexity estimation\n
Dependencies: Any tasks that must be completed first
"""
development_engineer_evaluation_agent= EvaluationAgent(openai_api_key,persona_dev_engineer_eval,development_engineer_evaluation_criteria,development_engineer_knowledge_agent,max_interactions=5)

# Routing Agent

agents = [
    {
        "name":"product manager agent",
        "description":"Act as a Product Manager who defines clear and detailed user stories based on the product specifications, identifying personas, actions, and outcomes for each feature.",
        "func": lambda x: product_manager_support_function(x)
    },
    {
        "name":"program manager agent",
        "description":"Act as a Program Manager who defines and organizes the product features by grouping related user stories into cohesive and high-level functional areas.",
        "func": lambda x: program_manager_support_function(x)
    },
    {
        "name":"development engineer agent",
        "description":"Act as a Development Engineer who defines the detailed development tasks required to implement each user story and feature of the product.",
        "func": lambda x: development_engineer_support_function(x)
    }

]
routing_agent = RoutingAgent(openai_api_key,agents)
# Job function persona support functions

# Each support function should:
#   1. Take the input query (e.g., a step from the action plan).
#   2. Get a response from the respective Knowledge Augmented Prompt Agent.
#   3. Have the response evaluated by the corresponding Evaluation Agent.
#   4. Return the final validated response.
def product_manager_support_function(input_query):
    response = product_manager_knowledge_agent.respond(input_query)
    evaluation_result=product_manager_evaluation_agent.evaluate(response)
    return evaluation_result["final_response"]
def program_manager_support_function(input_query):
    response = program_manager_knowledge_agent.respond(input_query)
    evaluation_result=program_manager_evaluation_agent.evaluate(response)
    return evaluation_result["final_response"]
def development_engineer_support_function(input_query):
    response = development_engineer_knowledge_agent.respond(input_query)
    evaluation_result=development_engineer_evaluation_agent.evaluate(response)
    return evaluation_result["final_response"]
# Run the workflow

print("\n*** Workflow execution started ***\n")
# Workflow Prompt
# ****
workflow_prompt = f"""create a comperhensive project plan for email router project as a technical project manager perspective, the plan should contain well defined user stories, product features, and detailed engineering tasks.
the product spec is: {product_spec}"""
# ****
print(f"Task to complete in this workflow, workflow prompt = {workflow_prompt}")

print("\nDefining workflow steps from the workflow prompt")
# TODO: 12 - Implement the workflow.
#   1. Use the 'action_planning_agent' to extract steps from the 'workflow_prompt'.
#   2. Initialize an empty list to store 'completed_steps'.
#   3. Loop through the extracted workflow steps:
#      a. For each step, use the 'routing_agent' to route the step to the appropriate support function.
#      b. Append the result to 'completed_steps'.
#      c. Print information about the step being executed and its result.
#   4. After the loop, print the final output of the workflow (the last completed step).
steps = action_planning_agent.extract_steps_from_prompt(workflow_prompt)
completed_steps = []
for step in steps:
    print(f"the current step is: {step}")
    result = routing_agent.route(step)
    completed_steps.append(result)
    print(f"the result is: {result}")
print(f"the steps to finish this product are  {completed_steps}")

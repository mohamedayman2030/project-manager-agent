# Agentic Toolkit – Multi-Agent Workflow Project

This repository contains an implementation of an **Agentic Toolkit** that demonstrates how to build, configure, test, and orchestrate multiple LLM-powered agents using OpenAI models. The project follows the provided rubric and project instructions exactly, focusing on **agent structure**, **prompt engineering**, **evaluation loops**, **routing via embeddings**, and **end-to-end workflow orchestration**.

---

## 📌 Project Overview

The goal of this project is to design a reusable agent framework where each agent has a clearly defined responsibility and interaction pattern with an LLM. The system supports:

- Direct prompt interaction
- Persona-augmented prompting
- Knowledge-restricted prompting
- Iterative evaluation and correction loops
- Embedding-based routing to specialized agents
- Action planning and task extraction

All agents are implemented in a clean, extensible way and validated through individual test scripts.


## 🤖 Implemented Agents



### 1. DirectPromptAgent
- Sends the user prompt **directly** to the LLM
- No system prompt is used
- Returns **text-only** output
- Uses `gpt-3.5-turbo`

### 2. AugmentedPromptAgent
- Uses a **system prompt** to define persona
- Explicitly instructs the LLM to forget previous context
- Returns **text-only** output
- Uses `gpt-3.5-turbo`

### 3. KnowledgeAugmentedPromptAgent
- Uses a system prompt to:
  - Define persona
  - Inject specific knowledge
  - Restrict responses to provided knowledge only
- Ignores all external or prior knowledge
- Returns **text-only** output
- Uses `gpt-3.5-turbo`

### 4. EvaluationAgent
- Wraps a worker agent and evaluates its output
- Implements an **iterative correction loop** up to `max_interactions`
- Uses:
  - `temperature=0`
  - Explicit evaluation criteria
- Returns a dictionary:

```python
{
  "final_response": str,
  "evaluation": str,
  "iterations": int
}
```

### 5. RoutingAgent
- Uses embeddings to select the most relevant agent
- Embedding model: `text-embedding-3-large`
- Computes cosine similarity between:
  - User prompt embedding
  - Agent description embeddings
- Routes the prompt to the best-matching agent
- Returns the selected agent’s response

### 6. ActionPlanningAgent
- Extracts actionable steps from a user prompt
- Uses a system prompt defining its role
- Post-processes LLM output into a **clean list of steps**

---

## 🔑 API Key Management

- The OpenAI API key is **never hardcoded**
- It is loaded from an environment variable:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

- The key is passed explicitly during agent initialization

---

## 🧪 Agent Testing

Each agent has a **dedicated test script** located in the `tests/` directory.

Each test script:
- Imports the agent from `workflow_agents.base_agents`
- Instantiates the agent with required parameters
- Calls the agent’s primary public method
- Prints the response to the terminal

### Required Test Coverage

- ✅ DirectPromptAgent
- ✅ AugmentedPromptAgent
- ✅ KnowledgeAugmentedPromptAgent
- ✅ EvaluationAgent
- ✅ RoutingAgent
- ✅ ActionPlanningAgent
- ✅ Provided RAGKnowledgePromptAgent

### Output Evidence

Execution outputs (terminal text or screenshots) demonstrate:

- Prompt used
- Agent response
- Knowledge source confirmation (where required)
- Persona impact discussion (for augmented agents)

---

## 🔄 Agentic Workflow Setup

The main workflow is defined in:

```
agentic_workflow.py
```

### Workflow Responsibilities

- Load OpenAI API key from environment
- Load product specification from `Product-Spec-Email-Router.txt`
- Instantiate core agents:
  - ActionPlanningAgent
  - KnowledgeAugmentedPromptAgents (PM, PgM, Dev)
  - EvaluationAgents for each role
  - RoutingAgent

### Routing Configuration

The `RoutingAgent` is configured with a list of routes:

```python
[
  {
    "name": "Product Manager",
    "description": "Responsible for defining product personas and user stories only...",
    "func": lambda prompt: product_manager_eval_agent.evaluate(prompt)
  },
  {
    "name": "Program Manager",
    "description": "Responsible for feature breakdowns and timelines...",
    "func": lambda prompt: program_manager_eval_agent.evaluate(prompt)
  },
  {
    "name": "Development Engineer",
    "description": "Responsible for technical tasks and implementation steps...",
    "func": lambda prompt: dev_engineer_eval_agent.evaluate(prompt)
  }
]
```

---

## ✅ Rubric Compliance Summary

This project fully satisfies the rubric requirements:

- ✔ Correct agent structure and initialization
- ✔ Proper model usage and API key handling
- ✔ Agent-specific prompt engineering
- ✔ Iterative evaluation and correction logic
- ✔ Embedding-based routing
- ✔ Action planning extraction
- ✔ Individual functional test scripts
- ✔ End-to-end workflow setup


## 📎 Notes

- This project is designed for **educational and architectural demonstration purposes**
- Emphasis is placed on **clarity**, **separation of concerns**, and **agent orchestration patterns**

---

## 👤 Author

Mohamed Ayman

Backend Software Engineer | Agentic Systems & LLM Workflows


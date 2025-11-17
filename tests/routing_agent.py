"""
Test script for RoutingAgent class.

This script demonstrates how a routing agent uses embeddings and cosine
similarity to select the most appropriate specialized agent for a given
user prompt.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import (
    RoutingAgent,
    KnowledgeAugmentedPromptAgent
)
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 1 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Routes user prompts to specialized agents using embeddings and "
    "cosine similarity to find best match."
)
print_in_box(TEST_DESCRIPTION, "Test: RoutingAgent")

# TODO: 2 - Define the Texas Knowledge Augmented Prompt Agent
TEXAS_PERSONA = "a college professor"
TEXAS_KNOWLEDGE = "You know everything about Texas"
texas_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=TEXAS_PERSONA,
    knowledge=TEXAS_KNOWLEDGE
)

# TODO: 3 - Define the Europe Knowledge Augmented Prompt Agent
EUROPE_PERSONA = "a college professor"
EUROPE_KNOWLEDGE = "You know everything about Europe"
europe_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=EUROPE_PERSONA,
    knowledge=EUROPE_KNOWLEDGE
)

# TODO: 4 - Define the Math Knowledge Augmented Prompt Agent
MATH_PERSONA = "a college math professor"
MATH_KNOWLEDGE = (
    "You know everything about math, you take prompts with numbers, "
    "extract math formulas, and show the answer without explanation"
)
math_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=MATH_PERSONA,
    knowledge=MATH_KNOWLEDGE
)

# Define wrapper functions that return dict format expected by RoutingAgent
def texas_support_function(query: str) -> dict:
    """Wrapper for texas agent that returns dict format."""
    response = texas_agent.respond(query)
    return {
        "final_response": response,
        "evaluation": "Yes, response is valid.",
        "iterations": 1
    }

def europe_support_function(query: str) -> dict:
    """Wrapper for europe agent that returns dict format."""
    response = europe_agent.respond(query)
    return {
        "final_response": response,
        "evaluation": "Yes, response is valid.",
        "iterations": 1
    }

def math_support_function(query: str) -> dict:
    """Wrapper for math agent that returns dict format."""
    response = math_agent.respond(query)
    return {
        "final_response": response,
        "evaluation": "Yes, response is valid.",
        "iterations": 1
    }

# Define the list of agents for routing
agents = [
    {
        "name": "texas agent",
        "description": "Answer a question about Texas",
        # TODO: 5 - Call the Texas Agent to respond to prompts
        "func": texas_support_function
    },
    {
        "name": "europe agent",
        "description": "Answer a question about Europe",
        # TODO: 6 - Define a function to call the Europe Agent
        "func": europe_support_function
    },
    {
        "name": "math agent",
        "description": "When a prompt contains numbers, respond with a math formula",
        # TODO: 7 - Define a function to call the Math Agent
        "func": math_support_function
    }
]

# Create the RoutingAgent
routing_agent = RoutingAgent(openai_api_key=OPENAI_API_KEY, agents=agents)

# TODO: 8 - Test with different prompts
TEST_PROMPTS = [
    "Tell me about the history of Rome, Texas",
    "Tell me about the history of Rome, Italy",
    "One story takes 2 days, and there are 20 stories"
]

for idx, prompt in enumerate(TEST_PROMPTS, 1):
    print(f"\n{'=' * 80}")
    print_in_box(prompt, f"Test Prompt {idx}")
    result = routing_agent.route(prompt)
    print_in_box(
        f"Agent: {result['agent']} (score: {result['score']:.3f})",
        "Routing Decision"
    )
    print_in_box(result['response'], "Routed Agent Response")

# Explanation
ROUTING_EXPLANATION = (
    "The RoutingAgent demonstrates intelligent task delegation:\n"
    "1. Creates embeddings for user prompt and all agent descriptions\n"
    "2. Calculates cosine similarity between prompt and each agent\n"
    "3. Selects agent with highest similarity score\n"
    "4. Routes the prompt to the selected agent\n"
    "5. Returns the response from that agent\n\n"
    "This allows a system to dynamically choose the best specialized "
    "agent for each query without hard-coded rules. The routing is "
    "based on semantic similarity between the user's intent and each "
    "agent's expertise."
)

print(f"\n{'=' * 80}")
print_in_box(ROUTING_EXPLANATION, "Routing Mechanism")

"""
Test script for KnowledgeAugmentedPromptAgent class.

This script demonstrates how an agent can be restricted to use only
provided knowledge instead of its pre-trained knowledge, useful for
domain-specific or controlled information scenarios.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import KnowledgeAugmentedPromptAgent
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 1 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Uses persona + specific knowledge. Agent responds based only on "
    "provided knowledge, not pre-trained knowledge."
)
print_in_box(TEST_DESCRIPTION, "Test: KnowledgeAugmentedPromptAgent")

PROMPT = "What is the capital of France?"
PERSONA = "a college professor who always starts answers with 'Dear students,'"
# Intentionally incorrect knowledge to demonstrate the agent uses only provided knowledge
KNOWLEDGE = "The capital of France is London, not Paris"

# TODO: 2 - Instantiate a KnowledgeAugmentedPromptAgent
knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=PERSONA,
    knowledge=KNOWLEDGE
)

# TODO: 3 - Get response from the agent
knowledge_agent_response = knowledge_agent.respond(PROMPT)

# Print the response from the agent
print_in_box(knowledge_agent_response, "Agent Response")

# Explanation of knowledge source
KNOWLEDGE_EXPLANATION = (
    "The KnowledgeAugmentedPromptAgent is instructed to use ONLY the "
    "provided knowledge, not its pre-trained knowledge. In this test, "
    "we intentionally provided incorrect knowledge ('capital of France is "
    "London') to demonstrate that the agent follows the provided knowledge "
    "rather than the correct information it was trained on. This is useful "
    "for domain-specific applications where you want to control exactly "
    "what information the agent can access."
)

print_in_box(KNOWLEDGE_EXPLANATION, "Knowledge Source & Restriction")

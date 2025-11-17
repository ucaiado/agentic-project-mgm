"""
Test script for AugmentedPromptAgent class.

This script demonstrates how a system prompt with a persona affects
LLM responses, providing context for how the agent should behave.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import AugmentedPromptAgent
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 1 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Adds system prompt with persona to guide LLM behavior. "
    "Persona defines role and response style."
)
print_in_box(TEST_DESCRIPTION, "Test: AugmentedPromptAgent")

PROMPT = "What is the capital of France?"
PERSONA = "a college professor who always starts answers with 'Dear students,'"

# TODO: 2 - Instantiate an object of AugmentedPromptAgent
# with the required parameters
augmented_agent = AugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=PERSONA
)

# TODO: 3 - Send the 'prompt' to the agent and store the response
augmented_agent_response = augmented_agent.respond(PROMPT)

# Print the response from the agent
print_in_box(augmented_agent_response, "Agent Response")

# TODO: 4 - Add a comment explaining knowledge source and persona effect
KNOWLEDGE_EXPLANATION = (
    "The AugmentedPromptAgent uses the same general knowledge from the "
    "underlying LLM model as DirectPromptAgent, but adds a system prompt "
    "that defines a persona. The persona ('college professor') shapes how "
    "the response is formatted and delivered, instructing the agent to "
    "start answers with 'Dear students,'. This demonstrates how system "
    "prompts can control response style without changing the factual content."
)

print_in_box(KNOWLEDGE_EXPLANATION, "Knowledge Source & Persona Effect")

"""
Test script for DirectPromptAgent class.

This script demonstrates the most basic form of agent interaction:
sending a prompt directly to an LLM without any additional context,
system prompts, or memory.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import DirectPromptAgent
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 2 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Sends user prompt directly to LLM without system prompt, "
    "additional context, or memory."
)
print_in_box(TEST_DESCRIPTION, "Test: DirectPromptAgent")

PROMPT = "What is the Capital of France?"

# TODO: 3 - Instantiate the DirectPromptAgent as direct_agent
direct_agent = DirectPromptAgent(openai_api_key=OPENAI_API_KEY)

# TODO: 4 - Use direct_agent to send the prompt and store the response
direct_agent_response = direct_agent.respond(PROMPT)

# Print the response from the agent
print_in_box(direct_agent_response, "Agent Response")

# TODO: 5 - Print knowledge source explanation
KNOWLEDGE_EXPLANATION = (
    "The DirectPromptAgent uses general knowledge from the underlying "
    "LLM model. The agent sends the user prompt directly to gpt-3.5-turbo "
    "without any system prompt, additional context, or specialized "
    "knowledge base. The response is generated purely from the model's "
    "pre-trained knowledge acquired during training on internet text, "
    "books, and other sources."
)

print_in_box(KNOWLEDGE_EXPLANATION, "Knowledge Source")

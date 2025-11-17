"""
Test script for ActionPlanningAgent class.

This script demonstrates how an action planning agent extracts relevant steps
from a knowledge base based on a user prompt, returning only the steps needed
to complete the requested action.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import ActionPlanningAgent
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 1 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Extracts relevant action steps from knowledge base based on user prompt."
)
print_in_box(TEST_DESCRIPTION, "Test: ActionPlanningAgent")

# TODO: 2 - Define knowledge base with available steps
KNOWLEDGE = """
Available steps for software development:
1. Write user stories from product requirements
2. Break down user stories into features
3. Create technical tasks from features
4. Set up development environment
5. Write unit tests for new features
6. Implement code for features
7. Run code review process
8. Deploy to staging environment
9. Run integration tests
10. Deploy to production
11. Create API documentation
12. Set up monitoring and alerts
13. Perform security audit
14. Write end-user documentation
"""

# TODO: 3 - Create the ActionPlanningAgent
action_agent = ActionPlanningAgent(
    openai_api_key=OPENAI_API_KEY,
    knowledge=KNOWLEDGE
)

# TODO: 4 - Test with different prompts
TEST_PROMPTS = [
    "I need to convert product requirements into development tasks",
    "I want to prepare for deploying a new feature to production",
    "Help me set up documentation for my new API"
]

for idx, prompt in enumerate(TEST_PROMPTS, 1):
    print_in_box(prompt, f"Test Prompt {idx}")

    # TODO: 5 - Extract steps from prompt
    steps = action_agent.extract_steps_from_prompt(prompt)

    # Format output - remove leading numbers from LLM response if present
    import re
    clean_steps = [re.sub(r'^\d+\.\s*', '', step) for step in steps]
    steps_text = "\n".join(f"{i}. {step}" for i, step in enumerate(clean_steps, 1))
    print_in_box(steps_text, "Extracted Steps")

# Explanation
PLANNING_EXPLANATION = (
    "The ActionPlanningAgent demonstrates intelligent step extraction:\n"
    "1. Receives a knowledge base with all available steps\n"
    "2. Analyzes user prompt to understand the requested action\n"
    "3. Identifies which steps from knowledge are relevant\n"
    "4. Returns only the necessary steps to complete the action\n"
    "5. Filters out irrelevant steps and empty lines\n\n"
    "This allows a system to dynamically create action plans from a "
    "large knowledge base without manually mapping each possible request "
    "to specific steps. The agent understands context and selects only "
    "what's needed."
)

print_in_box(PLANNING_EXPLANATION, "Planning Mechanism")

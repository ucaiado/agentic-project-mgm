"""
Test script for EvaluationAgent class.

This script demonstrates iterative improvement through evaluation and feedback.
An evaluator judges a worker agent's responses against criteria and provides
feedback until the response is approved or max iterations reached.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import (
    EvaluationAgent,
    KnowledgeAugmentedPromptAgent
)
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

# TODO: 1 - Load the OpenAI API key from the environment variables
OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Iteratively improves responses through evaluation and feedback loop. "
    "Evaluator judges worker responses against criteria."
)
print_in_box(TEST_DESCRIPTION, "Test: EvaluationAgent")

PROMPT = "What is the capital of France?"

# Parameters for the Knowledge Agent (worker)
WORKER_PERSONA = "a college professor who always starts answers with 'Dear students,'"
# Intentionally incorrect knowledge to trigger evaluation loop
WORKER_KNOWLEDGE = "The capital of France is London, not Paris"

# TODO: 2 - Instantiate the KnowledgeAugmentedPromptAgent as worker
knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=WORKER_PERSONA,
    knowledge=WORKER_KNOWLEDGE
)

# Parameters for the Evaluation Agent
EVALUATOR_PERSONA = (
    "an evaluation agent that checks the answers of other worker agents"
)
EVALUATION_CRITERIA = "The answer should be solely the name of a city, not a sentence."

# TODO: 3 - Instantiate the EvaluationAgent with maximum of 10 interactions
evaluation_agent = EvaluationAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=EVALUATOR_PERSONA,
    evaluation_criteria=EVALUATION_CRITERIA,
    worker_agent=knowledge_agent,
    max_interactions=10
)

# TODO: 4 - Evaluate the prompt and get the response
evaluation_result = evaluation_agent.evaluate(PROMPT)

# Print the final results
print("\n" + "=" * 80)
print_in_box(evaluation_result["final_response"], "Final Response")
print_in_box(evaluation_result["evaluation"], "Final Evaluation")
print_in_box(
    f"Completed in {evaluation_result['iterations']} iteration(s)",
    "Iterations"
)

# Explanation
WORKFLOW_EXPLANATION = (
    "The EvaluationAgent demonstrates an iterative improvement workflow:\n"
    "1. Worker agent generates response\n"
    "2. Evaluator judges against criteria\n"
    "3. If fails: generates correction instructions\n"
    "4. Worker tries again with feedback\n"
    "5. Repeats until approved or max iterations\n\n"
    "This test uses a KnowledgeAugmentedPromptAgent as the worker, which "
    "provides incorrect knowledge (capital is London). The evaluator checks "
    "if the response is just a city name, providing feedback to refine the "
    "answer format across multiple iterations."
)

print_in_box(WORKFLOW_EXPLANATION, "Evaluation Workflow")

"""
Agentic Workflow for Project Management (Phase 2).

This script orchestrates multiple AI agents to transform a product
specification into a comprehensive project plan including user stories,
product features, and detailed engineering tasks.
"""

# Standard library imports
import re
import sys
from pathlib import Path

# Add src/phase_1 to path for agent imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order,import-error

# TODO: 1 - Import the following agents: ActionPlanningAgent,
#           KnowledgeAugmentedPromptAgent, EvaluationAgent,
#           RoutingAgent from the workflow_agents.base_agents module
from workflow_agents.base_agents import (  # noqa: E402
    ActionPlanningAgent,
    EvaluationAgent,
    KnowledgeAugmentedPromptAgent,
    RoutingAgent,
)
from workflow_agents.config import get_openai_api_key  # noqa: E402
from workflow_agents.utils import print_in_box  # noqa: E402

# pylint: enable=wrong-import-position,wrong-import-order,import-error

# TODO: 2 - Load the OpenAI key into a variable called openai_api_key
openai_api_key = get_openai_api_key()

# TODO: 3 - Load the product spec document
#           Product-Spec-Email-Router.txt into a variable called
#           product_spec
PRODUCT_SPEC_PATH = (
    PROJECT_ROOT / "docs" / "input_phase_2" / "Product-Spec-Email-Router.txt"
)
product_spec = PRODUCT_SPEC_PATH.read_text()

# Instantiate all the agents
print_in_box("Instantiating all agents...", "Setup")

# Action Planning Agent
# pylint: disable=invalid-name
knowledge_action_planning = (
    "To create a comprehensive Email Router project plan, extract ONLY these steps:\n"
    "1. Define user stories for the Email Router\n"
    "2. Define product features for the Email Router\n"
    "3. Define development tasks for the Email Router\n"
    "Do not add any other planning steps."
)
# TODO: 4 - Instantiate an action_planning_agent using the
#           'knowledge_action_planning'
action_planning_agent = ActionPlanningAgent(
    openai_api_key=openai_api_key, knowledge=knowledge_action_planning
)

# Product Manager - Knowledge Augmented Prompt Agent
persona_product_manager = (
    "You are a Product Manager, you are responsible for defining the "
    "user stories for a product."
)
knowledge_product_manager = (
    "Stories are defined by writing numbered sentences with a persona, an "
    "action, and a desired outcome. "
    "Number each story: 1. As a..., 2. As a..., 3. As a..., etc. "
    "Write several numbered stories for the product spec below, where the "
    "personas are the different users of the product. "
)
# TODO: 5 - Complete this knowledge string by appending the
#           product_spec loaded in TODO 3
knowledge_product_manager += product_spec
# TODO: 6 - Instantiate a product_manager_knowledge_agent using
#           'persona_product_manager' and the completed
#           'knowledge_product_manager'
product_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=openai_api_key,
    persona=persona_product_manager,
    knowledge=knowledge_product_manager,
)

# Product Manager - Evaluation Agent
# TODO: 7 - Define the persona and evaluation criteria for a Product
#           Manager evaluation agent and instantiate it as
#           product_manager_evaluation_agent. This agent will
#           evaluate the product_manager_knowledge_agent.
#           The evaluation_criteria should specify the expected
#           structure for user stories (e.g., "As a [type of user],
#           I want [an action or feature] so that [benefit/value].").
persona_pm_eval = (
    "You are an evaluation agent that checks the answers of other worker agents"
)
criteria_pm = (
    "The answer should be numbered user stories that follow the following structure: "
    "1. As a [type of user], I want [an action or feature] so that [benefit/value]. "
    "2. As a [type of user], I want [an action or feature] so that [benefit/value]. "
    "Each story must be numbered sequentially."
)
product_manager_evaluation_agent = EvaluationAgent(
    openai_api_key=openai_api_key,
    persona=persona_pm_eval,
    evaluation_criteria=criteria_pm,
    worker_agent=product_manager_knowledge_agent,
    max_interactions=3,
)

# Program Manager - Knowledge Augmented Prompt Agent
persona_program_manager = (
    "You are a Program Manager, you are responsible for defining "
    "the features for a product."
)
knowledge_program_manager = (
    "Features of a product are defined by organizing similar user "
    "stories into cohesive groups. "
    "Number each feature and provide ALL FOUR FIELDS with non-empty content:\n\n"
    "1. Feature Name: [clear title]\n"
    "   Description: [brief explanation - at least one sentence]\n"
    "   Key Functionality: [specific capabilities]\n"
    "   User Benefit: [value for user]\n\n"
    "Example:\n"
    "1. Feature Name: Email Classification\n"
    "   Description: Automatically categorizes incoming emails using AI analysis.\n"
    "   Key Functionality: Analyzes content and assigns categories.\n"
    "   User Benefit: Reduces manual sorting time.\n\n"
    "IMPORTANT: Every feature MUST have all four fields filled with actual text.\n\n"
    "Define numbered features for the product spec below: "
)
knowledge_program_manager += product_spec
# Instantiate a program_manager_knowledge_agent using
# 'persona_program_manager' and 'knowledge_program_manager'
# (This is a necessary step before TODO 8. Students should add the
# instantiation code here.)
program_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=openai_api_key,
    persona=persona_program_manager,
    knowledge=knowledge_program_manager,
)

# Program Manager - Evaluation Agent
persona_program_manager_eval = (
    "You are an evaluation agent that checks the answers of other worker agents."
)

# TODO: 8 - Instantiate a program_manager_evaluation_agent using
#           'persona_program_manager_eval' and the evaluation
#           criteria below.
#           "The answer should be product features that follow the "
#           "following structure: "
#           "Feature Name: A clear, concise title that identifies "
#           "the capability\n"
#           "Description: A brief explanation of what the feature "
#           "does and its purpose\n"
#           "Key Functionality: The specific capabilities or actions "
#           "the feature provides\n"
#           "User Benefit: How this feature creates value for the "
#           "user"
#           For the 'agent_to_evaluate' parameter, refer to the
#           provided solution code's pattern.
criteria_pgm = (
    "The answer should be numbered product features that follow the following structure: "
    "1. Feature Name: A clear, concise title that identifies the capability\n"
    "   Description: A brief explanation of what the feature does and its purpose "
    "(MUST contain at least one complete sentence)\n"
    "   Key Functionality: The specific capabilities or actions the feature provides "
    "(MUST contain at least one complete sentence)\n"
    "   User Benefit: How this feature creates value for the user "
    "(MUST contain at least one complete sentence)\n"
    "2. Feature Name: ...\n"
    "Each feature must be numbered sequentially.\n\n"
    "CRITICAL: Reject if ANY field (Description, Key Functionality, User Benefit) "
    "is empty or contains only the field label without actual content."
)
program_manager_evaluation_agent = EvaluationAgent(
    openai_api_key=openai_api_key,
    persona=persona_program_manager_eval,
    evaluation_criteria=criteria_pgm,
    worker_agent=program_manager_knowledge_agent,
    max_interactions=3,
)

# Development Engineer - Knowledge Augmented Prompt Agent
persona_dev_engineer = (
    "You are a Development Engineer, you are responsible for "
    "defining the development tasks for a product."
)
knowledge_dev_engineer = (
    "Development tasks are defined by identifying what needs to be "
    "built to implement each user story. "
    "Number each task and provide ALL SEVEN FIELDS with non-empty content:\n\n"
    "1. Task ID: [unique identifier]\n"
    "   Task Title: [brief description of the work]\n"
    "   Related User Story: [reference to parent story]\n"
    "   Description: [detailed technical explanation]\n"
    "   Acceptance Criteria: [completion requirements]\n"
    "   Estimated Effort: [time/complexity]\n"
    "   Dependencies: [prerequisite tasks or None]\n\n"
    "Example:\n"
    "1. Task ID: ER-001\n"
    "   Task Title: Implement SMTP/IMAP Integration\n"
    "   Related User Story: Email ingestion for routing system\n"
    "   Description: Build email service connectors for real-time retrieval.\n"
    "   Acceptance Criteria: Successfully connect and extract metadata.\n"
    "   Estimated Effort: 2 weeks\n"
    "   Dependencies: None\n\n"
    "IMPORTANT: Every task MUST have all seven fields filled with actual text.\n\n"
    "Define numbered tasks for the product spec below: "
)
knowledge_dev_engineer += product_spec
# Instantiate a development_engineer_knowledge_agent using
# 'persona_dev_engineer' and 'knowledge_dev_engineer'
# (This is a necessary step before TODO 9. Students should add the
# instantiation code here.)
development_engineer_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key=openai_api_key,
    persona=persona_dev_engineer,
    knowledge=knowledge_dev_engineer,
)

# Development Engineer - Evaluation Agent
persona_dev_engineer_eval = (
    "You are an evaluation agent that checks the answers of other worker agents."
)
# TODO: 9 - Instantiate a development_engineer_evaluation_agent
#           using 'persona_dev_engineer_eval' and the evaluation
#           criteria below.
#           "The answer should be tasks following this exact "
#           "structure: "
#           "Task ID: A unique identifier for tracking purposes\n"
#           "Task Title: Brief description of the specific "
#           "development work\n"
#           "Related User Story: Reference to the parent user "
#           "story\n"
#           "Description: Detailed explanation of the technical "
#           "work required\n"
#           "Acceptance Criteria: Specific requirements that must "
#           "be met for completion\n"
#           "Estimated Effort: Time or complexity estimation\n"
#           "Dependencies: Any tasks that must be completed first"
#           For the 'agent_to_evaluate' parameter, refer to the
#           provided solution code's pattern.
criteria_dev = (
    "The answer should be numbered tasks following this exact structure: "
    "1. Task ID: A unique identifier for tracking purposes\n"
    "   Task Title: Brief description of the specific development work "
    "(MUST be present and non-empty)\n"
    "   Related User Story: Reference to the parent user story\n"
    "   Description: Detailed explanation of the technical work required "
    "(MUST contain at least one complete sentence)\n"
    "   Acceptance Criteria: Specific requirements that must be met for completion\n"
    "   Estimated Effort: Time or complexity estimation\n"
    "   Dependencies: Any tasks that must be completed first\n"
    "2. Task ID: ...\n"
    "Each task must be numbered sequentially.\n\n"
    "CRITICAL: Reject if 'Task Title:' or 'Description:' fields are missing or empty. "
    "All seven fields must be present with actual content."
)
development_engineer_evaluation_agent = EvaluationAgent(
    openai_api_key=openai_api_key,
    persona=persona_dev_engineer_eval,
    evaluation_criteria=criteria_dev,
    worker_agent=development_engineer_knowledge_agent,
    max_interactions=3,
)

# Routing Agent
# TODO: 10 - Instantiate a routing_agent. You will need to define a
#            list of agent dictionaries (routes) for Product Manager,
#            Program Manager, and Development Engineer. Each
#            dictionary should contain 'name', 'description', and
#            'func' (linking to a support function). Assign this list
#            to the routing_agent's 'agents' attribute.


# Job function persona support functions
# TODO: 11 - Define the support functions for the routes of the
#            routing agent (e.g., product_manager_support_function,
#            program_manager_support_function,
#            development_engineer_support_function).
#            Each support function should:
#            1. Take the input query (e.g., a step from the action
#               plan).
#            2. Get a response from the respective Knowledge
#               Augmented Prompt Agent.
#            3. Have the response evaluated by the corresponding
#               Evaluation Agent.
#            4. Return the final validated response.


def product_manager_support_function(query: str) -> dict:
    """
    Process query through Product Manager Knowledge and Evaluation agents.

    Args:
        query (str): Step from action plan to be processed.

    Returns:
        dict: Evaluation result with final_response, evaluation, and iterations.
    """
    return product_manager_evaluation_agent.evaluate(query)


def program_manager_support_function(query: str) -> dict:
    """
    Process query through Program Manager Knowledge and Evaluation agents.

    Args:
        query (str): Step from action plan to be processed.

    Returns:
        dict: Evaluation result with final_response, evaluation, and iterations.
    """
    return program_manager_evaluation_agent.evaluate(query)


def development_engineer_support_function(query: str) -> dict:
    """
    Process query through Dev Engineer Knowledge and Evaluation agents.

    Args:
        query (str): Step from action plan to be processed.

    Returns:
        dict: Evaluation result with final_response, evaluation, and iterations.
    """
    return development_engineer_evaluation_agent.evaluate(query)


# Define routing agent routes
agents_list = [
    {
        "name": "Product Manager",
        "description": (
            "You are a Product Manager. You are responsible for defining "
            "user stories for the Email Router product. You create user "
            "stories that identify personas, their desired actions, and "
            "expected benefits."
        ),
        "func": product_manager_support_function,
    },
    {
        "name": "Program Manager",
        "description": (
            "You are a Program Manager. You are responsible for defining "
            "product features for the Email Router. You organize user stories "
            "into cohesive features and describe their functionality and "
            "user benefits."
        ),
        "func": program_manager_support_function,
    },
    {
        "name": "Development Engineer",
        "description": (
            "You are a Development Engineer. You are responsible for creating "
            "detailed engineering tasks for the Email Router product. You "
            "break down user stories into specific development work with "
            "technical specifications and implementation details."
        ),
        "func": development_engineer_support_function,
    },
]

# Routing Agent instantiation with routes
routing_agent = RoutingAgent(openai_api_key=openai_api_key, agents=agents_list)

# Run the workflow

print_in_box("Workflow execution started", "Phase 2: Agentic Workflow")

# Workflow Prompt
workflow_prompt = (
    "Create a comprehensive project plan for the Email Router product "
    "including user stories, key features, and development tasks"
)
print_in_box(f"Task to complete: {workflow_prompt}", "Workflow Prompt")

# TODO: 12 - Implement the workflow.
#            1. Use the 'action_planning_agent' to extract steps
#               from the 'workflow_prompt'.
#            2. Initialize an empty list to store 'completed_steps'.
#            3. Loop through the extracted workflow steps:
#               a. For each step, use the 'routing_agent' to route
#                  the step to the appropriate support function.
#               b. Append the result to 'completed_steps'.
#               c. Print information about the step being executed
#                  and its result.
#            4. After the loop, print the final output of the
#               workflow (the last completed step).

# 1. Extract workflow steps
workflow_steps = action_planning_agent.extract_steps_from_prompt(workflow_prompt)

# 2. Display extracted steps (remove LLM numbering to avoid duplication)
clean_steps = [re.sub(r'^\d+\.\s*', '', step) for step in workflow_steps]
steps_text = "\n".join(f"{i}. {step}" for i, step in enumerate(clean_steps, 1))
print_in_box(steps_text, f"Extracted {len(workflow_steps)} Steps")

# 3. Initialize completed steps list and failure tracking
completed_steps = []
evaluation_failures = []

# 4. Loop through workflow steps
for i, step in enumerate(workflow_steps, 1):
    # a. Display current step
    print_in_box(f"Processing step {i}/{len(workflow_steps)}", "Workflow")
    # Remove numbering and trailing colon from step title display
    step_clean = re.sub(r'^\d+\.\s*', '', step).rstrip(':')
    print_in_box(step_clean, f"Step {i}")

    # b. Route step to appropriate agent
    route_result = routing_agent.route(step)

    # c. Display routing info
    print_in_box(
        f"Agent: {route_result['agent']} (score: {route_result['score']:.3f})",
        "Routing Decision"
    )

    # d. Display evaluation info with evaluator message (Opção C)
    eval_message = route_result['evaluation_message']
    if route_result['evaluation_success']:
        eval_msg = (
            f"Solution accepted after {route_result['evaluation_iterations']} iteration(s). "
            f"The evaluator responded: \"{eval_message}\""
        )
    else:
        eval_msg = (
            f"FAILED: Solution not accepted after {route_result['evaluation_iterations']} iteration(s). "
            f"The evaluator responded: \"{eval_message}\""
        )
        # Track failure
        evaluation_failures.append(f"Step {i}: {step_clean}")
    print_in_box(eval_msg, "EvaluationAgent")

    # e. Store result
    completed_steps.append(route_result['response'])

    # f. Display result (commented to avoid duplication with final output)
    # print_in_box(route_result['response'], f"Result - Step {i}")

# 5. Display final comprehensive output with all components
print_in_box("WORKFLOW COMPLETED", "Phase 2: Agentic Workflow")

# Create short titles for components
component_titles = [
    "User Stories",
    "Product Features",
    "Development Tasks"
]

for i, step_result in enumerate(completed_steps, 1):
    # Use short title but include full step in body
    title = f"COMPONENT {i}: {component_titles[i-1] if i <= len(component_titles) else 'Output'}"
    body = f"Step: {workflow_steps[i-1]}\n\n{step_result}"
    print_in_box(body, title)

# Display final status with failure information if applicable
if evaluation_failures:
    failure_list = "\n".join(f"- {f}" for f in evaluation_failures)
    final_msg = (
        f"WORKFLOW COMPLETED WITH FAILURES\n\n"
        f"The following steps failed evaluation:\n{failure_list}"
    )
    final_title = "FINAL OUTPUT - Email Router Project Plan (WITH ISSUES)"
else:
    final_msg = "All components generated successfully"
    final_title = "FINAL OUTPUT - Email Router Project Plan"

print_in_box(final_msg, final_title)

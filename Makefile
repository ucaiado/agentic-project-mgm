SHELL := /bin/bash
DEFAULT_GOAL := help
LINT_FILE ?= src/phase_2/agentic_workflow.py

help:  ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

docker-build:  ## Build the Docker image for agentic workflow
	docker-compose build

bash:  ## Open an interactive terminal in Docker container
	docker-compose run --rm agentic-workflow bash

lint-files:  ## Run ruff and pylint on specified file (PARAMETER: LINT_FILE)
	docker-compose run --rm agentic-workflow bash -c "ruff format $(LINT_FILE) & ruff check $(LINT_FILE) --fix & pylint $(LINT_FILE)"

# Phase 1 - Individual Agent Tests
test-all:  ## Run all agent tests and save outputs to docs/output_phase_1/
	time docker-compose run --rm agentic-workflow bash scripts/test_all_agents.sh

test-direct:  ## Test DirectPromptAgent
	docker-compose run --rm agentic-workflow bash scripts/test_direct_prompt.sh

test-augmented:  ## Test AugmentedPromptAgent
	docker-compose run --rm agentic-workflow bash scripts/test_augmented_prompt.sh

test-knowledge:  ## Test KnowledgeAugmentedPromptAgent
	docker-compose run --rm agentic-workflow bash scripts/test_knowledge_augmented.sh

test-rag:  ## Test RAGKnowledgePromptAgent
	docker-compose run --rm agentic-workflow bash scripts/test_rag_knowledge.sh

test-evaluation:  ## Test EvaluationAgent
	docker-compose run --rm agentic-workflow bash scripts/test_evaluation.sh

test-routing:  ## Test RoutingAgent
	docker-compose run --rm agentic-workflow bash scripts/test_routing.sh

test-action:  ## Test ActionPlanningAgent
	docker-compose run --rm agentic-workflow bash scripts/test_action_planning.sh

# Phase 2 - Agentic Workflow
run-workflow:  ## Execute complete orchestrated workflow
	docker-compose run --rm agentic-workflow bash scripts/run_workflow.sh

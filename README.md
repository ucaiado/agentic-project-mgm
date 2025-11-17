AI-Powered Agentic Workflow for Project Management
==============================

This project is part of the [Agentic AI Nanodegree](https://www.udacity.com/course/agentic-ai--nd900)
 program from Udacity. I develop a reusable library of AI agents and orchestrate
 them into an intelligent workflow that transforms product specifications into
 structured user stories, features, and engineering tasks. The solution consists
 of two phases: (1) a toolkit of seven specialized agents with distinct
 capabilities, and (2) a workflow implementation that coordinates these agents
 to perform multi-step project management tasks.


### Install
To set up your environment to run the code in this repository, start by
 installing Docker and Make in your machine. Then, run the following command

```shell
$ make docker-build
```


### Run
In a terminal or command window, navigate to the top-level project directory
 `agentic-project-mgm/` (that contains this README) and run the following
 commands.

**Test all agents (Phase 1):**
```shell
$ make test-all
```

**Test individual agents:**
```shell
$ make test-direct          # Test DirectPromptAgent
$ make test-augmented       # Test AugmentedPromptAgent
$ make test-knowledge       # Test KnowledgeAugmentedPromptAgent
$ make test-evaluation      # Test EvaluationAgent
$ make test-rag             # Test RAGKnowledgePromptAgent
$ make test-routing         # Test RoutingAgent
$ make test-action          # Test ActionPlanningAgent
```

Test outputs are automatically saved to `docs/output_phase_1/`.

**Run the agentic workflow (Phase 2):**
```shell
$ make run-workflow         # Execute complete orchestrated workflow
```

Workflow outputs are automatically saved to `docs/output_phase_2/`.


### Project Structure
```
agentic-implementation/
├── src/
│   ├── phase_1/
│   │   └── workflow_agents/    # 7 reusable AI agents library
│   └── phase_2/
│       └── agentic_workflow.py # Orchestrated workflow implementation
├── tests/                      # Individual agent test scripts
├── scripts/                    # Bash automation (test runners, workflow)
├── docs/
│   ├── input_phase_2/          # Product specifications
│   ├── output_phase_1/         # Individual agent test outputs
│   └── output_phase_2/         # Workflow execution outputs
├── Dockerfile & docker-compose.yml
└── Makefile                    # Automation commands
```

For detailed project overview, see `docs/project_overview.md`.


### Agentic Workflow Analysis & Reflection

#### Test Results - Workflow Adaptability

**Prompt 1: "What would the development tasks for this product be?"**

- **Steps Generated:** 11 generic meta-steps about development process
- **Primary Agents:** Development Engineer (7 steps), Program Manager
  (3 steps), Product Manager (1 step)
- **Output Characteristics:** Generated procedural guidelines like "Review
  the product specification" instead of actual Email Router deliverables.
- **Observations:** Routing and evaluation worked correctly, but generic
  prompt led to meta-planning instead of concrete artifacts.

**Prompt 2: "Define only the key features for the Email Router product"**

- **Steps Generated:** 5 concrete features (Email forwarding, filtering,
  scheduling, templates, notifications)
- **Primary Agents:** Program Manager (4 steps), Development Engineer
  (1 step)
- **Output Characteristics:** Specific Email Router features with detailed
  user stories, functionality descriptions, and user benefits. One step
  required 3 evaluation iterations to meet task structure criteria.
- **Observations:** More specific prompt produced concrete deliverables.
  Routing correctly identified feature-oriented work for Program Manager.
  Output quality significantly improved with focused objective.


### License
The contents of this repository are covered under the [MIT License](LICENSE). 

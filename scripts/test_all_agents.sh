#!/bin/bash
# Test all agents and save outputs to docs/output_phase_1/

set -e

OUTPUT_DIR="/app/docs/output_phase_1"

echo "Running all agent tests..."
echo "Output directory: ${OUTPUT_DIR}"
echo ""

# Test DirectPromptAgent
echo "Testing DirectPromptAgent..."
bash /app/scripts/test_direct_prompt.sh > "${OUTPUT_DIR}/test_direct_prompt.txt" 2>&1
echo "✓ DirectPromptAgent test completed"

# Test AugmentedPromptAgent
echo "Testing AugmentedPromptAgent..."
bash /app/scripts/test_augmented_prompt.sh > "${OUTPUT_DIR}/test_augmented_prompt.txt" 2>&1
echo "✓ AugmentedPromptAgent test completed"

# Test KnowledgeAugmentedPromptAgent
echo "Testing KnowledgeAugmentedPromptAgent..."
bash /app/scripts/test_knowledge_augmented.sh > "${OUTPUT_DIR}/test_knowledge_augmented.txt" 2>&1
echo "✓ KnowledgeAugmentedPromptAgent test completed"

# Test EvaluationAgent
echo "Testing EvaluationAgent..."
bash /app/scripts/test_evaluation.sh > "${OUTPUT_DIR}/test_evaluation.txt" 2>&1
echo "✓ EvaluationAgent test completed"

# Test RAGKnowledgePromptAgent
echo "Testing RAGKnowledgePromptAgent..."
bash /app/scripts/test_rag_knowledge.sh > "${OUTPUT_DIR}/test_rag_knowledge.txt" 2>&1
echo "✓ RAGKnowledgePromptAgent test completed"

# Test RoutingAgent
echo "Testing RoutingAgent..."
bash /app/scripts/test_routing.sh > "${OUTPUT_DIR}/test_routing.txt" 2>&1
echo "✓ RoutingAgent test completed"

# Test ActionPlanningAgent
echo "Testing ActionPlanningAgent..."
bash /app/scripts/test_action_planning.sh > "${OUTPUT_DIR}/test_action_planning.txt" 2>&1
echo "✓ ActionPlanningAgent test completed"

echo ""
echo "All tests completed. Outputs saved to ${OUTPUT_DIR}"

#!/bin/bash
# Script to run the Phase 2 agentic workflow

# Navigate to phase_2 directory and run
cd /app/src/phase_2 || exit 1

# Run the workflow and save output
OUTPUT_DIR="/app/docs/output_phase_2"
OUTPUT_FILE="${OUTPUT_DIR}/workflow_output.txt"

echo "Output will be saved to: ${OUTPUT_FILE}"
echo ""

# Run workflow with time measurement
time python agentic_workflow.py | tee "${OUTPUT_FILE}"

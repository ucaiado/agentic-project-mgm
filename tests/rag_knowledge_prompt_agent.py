"""
Test script for RAGKnowledgePromptAgent class.

This script demonstrates Retrieval-Augmented Generation (RAG) where the agent
chunks a large text corpus, creates embeddings, and uses cosine similarity
to find the most relevant chunk for answering prompts.
"""

import sys
from pathlib import Path

# Add src/phase_1 to path (required before local imports)
sys.path.append(str(Path(__file__).parent.parent / "src" / "phase_1"))

# pylint: disable=wrong-import-position,wrong-import-order
# Local imports must come after sys.path modification
from workflow_agents.base_agents import RAGKnowledgePromptAgent
from workflow_agents.utils import print_in_box
from workflow_agents.config import get_openai_api_key
# pylint: enable=wrong-import-position,wrong-import-order

OPENAI_API_KEY = get_openai_api_key()

# Print test description
TEST_DESCRIPTION = (
    "Uses RAG to retrieve relevant chunks from large corpus using embeddings. "
    "Finds most similar chunk via cosine similarity."
)
print_in_box(TEST_DESCRIPTION, "Test: RAGKnowledgePromptAgent")

PERSONA = "a college professor who always starts answers with 'Dear students,'"

# Create RAG agent with chunking parameters
rag_agent = RAGKnowledgePromptAgent(
    openai_api_key=OPENAI_API_KEY,
    persona=PERSONA,
    chunk_size=2000,
    chunk_overlap=100
)

# Large knowledge corpus about Clara
KNOWLEDGE_TEXT = """
In the historic city of Boston, Clara, a marine biologist and science communicator, began each morning analyzing sonar data to track whale migration patterns along the Atlantic coast.
She spent her afternoons in a university lab, researching CRISPR-based gene editing to restore coral reefs damaged by ocean acidification and warming.
Clara was the daughter of Ukrainian immigrants—Olena and Mykola—who fled their homeland in the late 1980s after the Chernobyl disaster brought instability and fear to their quiet life near Kyiv.

Her father, Mykola, had been a radio engineer at a local observatory, skilled in repairing Soviet-era radio telescopes and radar systems that tracked both weather patterns and cosmic noise.
He often told Clara stories about jury-rigging radio antennas during snowstorms and helping amateur astronomers decode signals from distant pulsars.
Her mother, Olena, was a physics teacher with a hidden love for poetry and dissident literature. In the evenings, she would read from both Ukrainian folklore and banned Western science fiction.
They survived harsh winters, electricity blackouts, and the collapse of the Soviet economy, but always prioritized education and storytelling in their home.
Clara's childhood was shaped by tales of how her parents shared soldering irons with neighbors, built makeshift telescopes, and taught physics to students with no textbooks but endless curiosity.

Inspired by their resilience and thirst for knowledge, Clara created a podcast called **"Crosscurrents"**, a show that explored the intersection of science, culture, and ethics.
Each week, she interviewed researchers, engineers, artists, and activists—from marine ecologists and AI ethicists to digital archivists preserving endangered languages.
Topics ranged from brain-computer interfaces, neuroplasticity, and climate migration to LLM prompt engineering, decentralized identity, and indigenous knowledge systems.
In one popular episode, she explored how retrieval-augmented generation (RAG) could help scientific researchers find niche studies buried in decades-old journals.
In another, she interviewed a Ukrainian linguist about preserving dialects lost during the Soviet era, drawing parallels to language loss in marine mammal populations.

Clara also used her technical skills to build Python-based dashboards that visualized ocean temperature anomalies and biodiversity loss, often collaborating with her best friend Amir, a data engineer working on smart city infrastructure.
Together, they discussed smart grids, blockchain for sustainability, quantum encryption, and misinformation detection in synthetic media.
At a dockside café near Boston Harbor, they often debated the ethical implications of generative AI, autonomous weapons, and the carbon footprint of LLM training runs.

In quieter moments, Clara translated traditional Ukrainian embroidery patterns into generative AI art, donating proceeds to digital archives preserving Eastern European culture.
She contributed to open-source projects involving semantic search, vector databases, and multimodal embeddings—often experimenting with few-shot learning and graph-based retrieval techniques to improve her podcast's episode discovery engine.

One night, while sharing homemade borscht, Clara told Amir how her grandparents once used Morse code to transmit encrypted weather updates through the Carpathian Mountains during World War II.
The story sparked a conversation about ancient navigation, space weather interference with submarine cables, and the neuroscience behind why humans create myths to understand uncertainty.

To Clara, knowledge was a living system—retrieved from the past, generated in the present, and evolving toward the future.
Her life and work were testaments to the power of connecting across disciplines, borders, and generations—exactly the kind of story that RAG models were born to find.
"""

print("\nChunking knowledge text...")
chunks = rag_agent.chunk_text(KNOWLEDGE_TEXT)
print(f"Created {len(chunks)} chunks")

print("\nCalculating embeddings for chunks...")
embeddings_df = rag_agent.calculate_embeddings()
print(f"Embeddings calculated for {len(embeddings_df)} chunks")

PROMPT = "What is the podcast that Clara hosts about?"

print(f"\nQuerying RAG system with prompt: '{PROMPT}'")
response = rag_agent.find_prompt_in_knowledge(PROMPT)

print_in_box(response, "Agent Response")

# Explanation
RAG_EXPLANATION = (
    "The RAGKnowledgePromptAgent demonstrates Retrieval-Augmented Generation:\n"
    "1. Chunks large text corpus into manageable pieces\n"
    "2. Creates embeddings for each chunk using text-embedding-3-large\n"
    "3. Stores chunks and embeddings in CSV files\n"
    "4. For a prompt: creates embedding and calculates cosine similarity\n"
    "5. Retrieves the most relevant chunk (highest similarity)\n"
    "6. Uses that chunk as context for LLM to generate response\n\n"
    "This is powerful for large knowledge bases where the full text "
    "would exceed LLM context limits. Only the most relevant chunk "
    "is sent to the LLM for answering the question."
)

print_in_box(RAG_EXPLANATION, "RAG Workflow")

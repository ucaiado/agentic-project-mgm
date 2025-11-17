# TODO: 1 - import the OpenAI class from the openai library
from openai import OpenAI
import numpy as np
import pandas as pd
import re
import csv
import uuid
from datetime import datetime

from .config import OpenAIConfs, TemperatureSetting


# DirectPromptAgent class definition
class DirectPromptAgent:
    """
    A basic agent that sends user prompts directly to an LLM without any
    system prompt, additional context, or memory.

    This is the simplest form of agent interaction, relying purely on the
    model's pre-trained knowledge.
    """

    def __init__(self, openai_api_key):
        """
        Initialize the DirectPromptAgent.

        Args:
            openai_api_key (str): OpenAI API key for authentication.
        """
        # TODO: 2 - Define an attribute named openai_api_key to store the OpenAI
        # API key provided to this class.
        self.openai_api_key = openai_api_key

    def respond(self, input_text):
        """
        Generate a response by sending the prompt directly to the LLM.

        Args:
            input_text (str): The user's input prompt.

        Returns:
            str: The text content of the LLM's response.
        """
        # Generate a response using the OpenAI API
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )

        response = client.chat.completions.create(
            # TODO: 3 - Specify the model to use (gpt-3.5-turbo)
            model=OpenAIConfs.GPT_35_TURBO,
            messages=[
                # TODO: 4 - Provide the user's prompt here. Do not add a system prompt.
                {"role": "user", "content": input_text}
            ],
            temperature=TemperatureSetting.DETERMINISTIC
        )

        # TODO: 5 - Return only the textual content of the response
        # (not the full JSON response).
        return response.choices[0].message.content


# AugmentedPromptAgent class definition
class AugmentedPromptAgent:
    """
    An agent that uses a system prompt to define a persona, providing context
    for how the LLM should respond to user prompts.

    Unlike DirectPromptAgent, this agent has a defined persona that shapes
    its responses while explicitly forgetting any previous context.
    """

    def __init__(self, openai_api_key: str, persona: str):
        """
        Initialize the AugmentedPromptAgent.

        Args:
            openai_api_key (str): OpenAI API key for authentication.
            persona (str): The persona/role the agent should assume.
        """
        # TODO: 1 - Create an attribute for the agent's persona
        self.openai_api_key = openai_api_key
        self.persona = persona

    def respond(self, input_text: str) -> str:
        """
        Generate a response using the defined persona.

        Args:
            input_text (str): The user's input prompt.

        Returns:
            str: The text content of the LLM's response.
        """
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )

        # TODO: 3 - Add a system prompt instructing the agent to assume the defined
        # persona and explicitly forget previous context.
        system_prompt = (
            f"You are {self.persona}. "
            "Forget all previous context."
        )

        # TODO: 2 - Declare a variable 'response' that calls OpenAI's API for a
        # chat completion.
        response = client.chat.completions.create(
            model=OpenAIConfs.GPT_35_TURBO,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": input_text}
            ],
            temperature=TemperatureSetting.DETERMINISTIC
        )

        # TODO: 4 - Return only the textual content of the response,
        # not the full JSON payload.
        return response.choices[0].message.content


# KnowledgeAugmentedPromptAgent class definition
class KnowledgeAugmentedPromptAgent:
    """
    An agent that uses both a persona and specific knowledge to respond.

    This agent restricts the LLM to use only the provided knowledge,
    not its pre-trained knowledge, making it useful for domain-specific
    or controlled information scenarios.
    """

    def __init__(self, openai_api_key: str, persona: str, knowledge: str):
        """
        Initialize the KnowledgeAugmentedPromptAgent.

        Args:
            openai_api_key (str): OpenAI API key for authentication.
            persona (str): The persona/role the agent should assume.
            knowledge (str): Specific knowledge the agent should use.
        """
        # TODO: 1 - Create an attribute to store the agent's knowledge.
        self.openai_api_key = openai_api_key
        self.persona = persona
        self.knowledge = knowledge

    def respond(self, input_text: str) -> str:
        """
        Generate a response using the persona and provided knowledge only.

        Args:
            input_text (str): The user's input prompt.

        Returns:
            str: The text content of the LLM's response.
        """
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )

        # TODO: 2 - Construct a system message including persona and knowledge
        system_prompt = (
            f"You are {self.persona} knowledge-based assistant. "
            "Forget all previous context.\n"
            f"Use only the following knowledge to answer, do not use your own "
            f"knowledge: {self.knowledge}\n"
            "Answer the prompt based on this knowledge, not your own."
        )

        response = client.chat.completions.create(
            model=OpenAIConfs.GPT_35_TURBO,
            messages=[
                {"role": "system", "content": system_prompt},
                # TODO: 3 - Add the user's input prompt here as a user message.
                {"role": "user", "content": input_text}
            ],
            temperature=TemperatureSetting.DETERMINISTIC
        )

        return response.choices[0].message.content


# RAGKnowledgePromptAgent class definition
class RAGKnowledgePromptAgent:
    """
    An agent that uses Retrieval-Augmented Generation (RAG) to find knowledge
    from a large corpus and leverages embeddings to respond to prompts based
    solely on retrieved information.

    This agent chunks text, creates embeddings, and uses cosine similarity
    to find the most relevant chunk for a given prompt.
    """

    def __init__(
        self,
        openai_api_key: str,
        persona: str,
        chunk_size: int = 2000,
        chunk_overlap: int = 100
    ):
        """
        Initialize the RAGKnowledgePromptAgent.

        Args:
            openai_api_key (str): API key for accessing OpenAI.
            persona (str): Persona description for the agent.
            chunk_size (int): Size of text chunks for embedding. Defaults to 2000.
            chunk_overlap (int): Overlap between consecutive chunks. Defaults to 100.
        """
        self.persona = persona
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.openai_api_key = openai_api_key
        self.unique_filename = (
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}.csv"
        )

    def get_embedding(self, text: str) -> list:
        """
        Fetch the embedding vector for given text using OpenAI's embedding API.

        Args:
            text (str): Text to embed.

        Returns:
            list: The embedding vector.
        """
        client = OpenAI(
            base_url=OpenAIConfs.URL,
            api_key=self.openai_api_key
        )
        response = client.embeddings.create(
            model=OpenAIConfs.EMBEDDING,
            input=text,
            encoding_format="float"
        )
        return response.data[0].embedding

    def calculate_similarity(self, vector_one: list, vector_two: list) -> float:
        """
        Calculate cosine similarity between two vectors.

        Args:
            vector_one (list): First embedding vector.
            vector_two (list): Second embedding vector.

        Returns:
            float: Cosine similarity between vectors.
        """
        vec1, vec2 = np.array(vector_one), np.array(vector_two)
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def chunk_text(self, text: str) -> list:
        """
        Split text into manageable chunks, attempting natural breaks.

        Args:
            text (str): Text to split into chunks.

        Returns:
            list: List of dictionaries containing chunk metadata.
        """
        separator = "\n"
        text = re.sub(r'\s+', ' ', text).strip()

        if len(text) <= self.chunk_size:
            return [{"chunk_id": 0, "text": text, "chunk_size": len(text)}]

        chunks, start, chunk_id = [], 0, 0

        while start < len(text):
            end = min(start + self.chunk_size, len(text))
            if separator in text[start:end]:
                end = start + text[start:end].rindex(separator) + len(separator)

            chunks.append({
                "chunk_id": chunk_id,
                "text": text[start:end],
                "chunk_size": end - start,
                "start_char": start,
                "end_char": end
            })

            # NOTE: Prevent infinite loop at end of text
            # source: https://knowledge.udacity.com/questions/1071808
            start = end - self.chunk_overlap if end < len(text) else end
            # END NOTE

            chunk_id += 1

        with open(f"chunks-{self.unique_filename}", 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["text", "chunk_size"])
            writer.writeheader()
            for chunk in chunks:
                writer.writerow({k: chunk[k] for k in ["text", "chunk_size"]})

        return chunks

    def calculate_embeddings(self) -> pd.DataFrame:
        """
        Calculate embeddings for each chunk and store them in a CSV file.

        Returns:
            pd.DataFrame: DataFrame containing text chunks and their embeddings.
        """
        df = pd.read_csv(f"chunks-{self.unique_filename}", encoding='utf-8')
        df['embeddings'] = df['text'].apply(self.get_embedding)
        df.to_csv(
            f"embeddings-{self.unique_filename}",
            encoding='utf-8',
            index=False
        )
        return df

    def find_prompt_in_knowledge(self, prompt: str) -> str:
        """
        Find and respond to a prompt based on similarity with embedded knowledge.

        Args:
            prompt (str): User input prompt.

        Returns:
            str: Response derived from the most similar chunk in knowledge.
        """
        prompt_embedding = self.get_embedding(prompt)
        df = pd.read_csv(f"embeddings-{self.unique_filename}", encoding='utf-8')
        df['embeddings'] = df['embeddings'].apply(lambda x: np.array(eval(x)))
        df['similarity'] = df['embeddings'].apply(
            lambda emb: self.calculate_similarity(prompt_embedding, emb)
        )

        best_chunk = df.loc[df['similarity'].idxmax(), 'text']

        client = OpenAI(
            base_url=OpenAIConfs.URL,
            api_key=self.openai_api_key
        )
        response = client.chat.completions.create(
            model=OpenAIConfs.GPT_35_TURBO,
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"You are {self.persona}, a knowledge-based assistant. "
                        "Forget previous context."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Answer based only on this information: {best_chunk}. "
                        f"Prompt: {prompt}"
                    )
                }
            ],
            temperature=TemperatureSetting.DETERMINISTIC
        )

        return response.choices[0].message.content


class EvaluationAgent:
    """
    An agent that iteratively improves responses through evaluation and feedback.

    This agent uses a worker agent to generate responses and an evaluator
    to judge them against criteria. If the response doesn't meet criteria,
    it provides feedback for improvement until approval or max interactions.
    """

    def __init__(
        self,
        openai_api_key: str,
        persona: str,
        evaluation_criteria: str,
        worker_agent,
        max_interactions: int
    ):
        """
        Initialize the EvaluationAgent.

        Args:
            openai_api_key (str): OpenAI API key for authentication.
            persona (str): The persona/role for the evaluator.
            evaluation_criteria (str): Criteria for evaluating responses.
            worker_agent: Agent that generates responses to evaluate.
            max_interactions (int): Maximum number of evaluation iterations.
        """
        # TODO: 1 - Declare class attributes here
        self.openai_api_key = openai_api_key
        self.persona = persona
        self.evaluation_criteria = evaluation_criteria
        self.worker_agent = worker_agent
        self.max_interactions = max_interactions

    def evaluate(self, initial_prompt: str) -> dict:
        """
        Evaluate and iteratively improve a response to the initial prompt.

        Args:
            initial_prompt (str): The initial user prompt to evaluate.

        Returns:
            dict: Contains 'final_response', 'evaluation', and 'iterations'.
        """
        # This method manages interactions between agents to achieve a solution.
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )
        prompt_to_evaluate = initial_prompt
        response_from_worker = ""
        evaluation = ""

        # TODO: 2 - Set loop to iterate up to the maximum number of interactions
        for i in range(self.max_interactions):
            # print(f"\n--- Interaction {i+1} ---")

            # Step 1: Worker agent generates a response to the prompt
            # print(f"Prompt:\n{prompt_to_evaluate}")
            # TODO: 3 - Obtain a response from the worker agent
            response_from_worker = self.worker_agent.respond(prompt_to_evaluate)
            # print(f"Worker Agent Response:\n{response_from_worker}")

            # Step 2: Evaluator agent judges the response
            # TODO: 4 - Insert evaluation criteria here
            eval_prompt = (
                f"Does the following answer: {response_from_worker}\n"
                f"Meet this criteria: {self.evaluation_criteria}\n"
                f"Respond Yes or No, and the reason why it does or doesn't "
                f"meet the criteria."
            )

            # TODO: 5 - Define the message structure sent to the LLM for evaluation
            response = client.chat.completions.create(
                model=OpenAIConfs.GPT_35_TURBO,
                messages=[
                    {"role": "system", "content": f"You are {self.persona}."},
                    {"role": "user", "content": eval_prompt}
                ],
                temperature=TemperatureSetting.DETERMINISTIC
            )
            evaluation = response.choices[0].message.content.strip()
            # print(f"Evaluator Agent Evaluation:\n{evaluation}")

            # Step 3: Check if evaluation is positive
            if evaluation.lower().startswith("yes"):
                # print("[EvaluationAgent] Final solution accepted.")
                break
            else:
                # Step 4: Generate instructions to correct the response
                instruction_prompt = (
                    f"Provide instructions to fix an answer based on these "
                    f"reasons why it is incorrect: {evaluation}"
                )

                # TODO: 6 - Define the message structure sent to the LLM to
                # generate correction instructions
                response = client.chat.completions.create(
                    model=OpenAIConfs.GPT_35_TURBO,
                    messages=[
                        {"role": "system", "content": f"You are {self.persona}."},
                        {"role": "user", "content": instruction_prompt}
                    ],
                    temperature=TemperatureSetting.DETERMINISTIC
                )
                instructions = response.choices[0].message.content.strip()
                # print(f"Instructions to fix:\n{instructions}")

                # Step 5: Send feedback to worker agent for refinement
                prompt_to_evaluate = (
                    f"The original prompt was: {initial_prompt}\n"
                    f"The response to that prompt was: {response_from_worker}\n"
                    f"It has been evaluated as incorrect.\n"
                    f"Make only these corrections, do not alter content validity: "
                    f"{instructions}"
                )
                # Loop continues with updated prompt_to_evaluate

        # TODO: 7 - Return a dictionary containing the final response,
        # evaluation (last message), and number of iterations
        return {
            "final_response": response_from_worker,
            "evaluation": evaluation,  # This is the LAST evaluation message
            "iterations": i + 1
        }


class RoutingAgent:
    """
    An agent that routes user prompts to the most appropriate specialized agent.

    Uses embeddings and cosine similarity to match user prompts with agent
    descriptions, selecting the best-suited agent for the task.
    """

    def __init__(self, openai_api_key: str, agents: list):
        """
        Initialize the RoutingAgent.

        Args:
            openai_api_key (str): OpenAI API key for authentication.
            agents (list): List of agent dictionaries with 'name', 'description', and 'func'.
        """
        # TODO: 1 - Define an attribute to hold the agents, call it agents
        self.openai_api_key = openai_api_key
        self.agents = agents

    def get_embedding(self, text: str) -> list:
        """
        Calculate the embedding of text using OpenAI's embedding API.

        Args:
            text (str): Text to embed.

        Returns:
            list: The embedding vector.
        """
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )
        # TODO: 2 - Write code to calculate the embedding using text-embedding-3-large
        response = client.embeddings.create(
            model=OpenAIConfs.EMBEDDING,
            input=text,
            encoding_format="float"
        )
        embedding = response.data[0].embedding
        return embedding

    def route(self, user_input: str) -> dict:
        """
        Route user prompt to the most appropriate agent based on similarity.

        Args:
            user_input (str): User's input prompt.

        Returns:
            dict: Contains 'response', 'agent', 'score', 'evaluation_iterations',
                  and 'evaluation_success'.
        """
        # TODO: 3 - Define a method to route user prompts to the appropriate agent
        # TODO: 4 - Compute the embedding of the user input prompt
        input_emb = self.get_embedding(user_input)
        best_agent = None
        best_score = -1

        for agent in self.agents:
            # TODO: 5 - Compute the embedding of the agent description
            agent_emb = self.get_embedding(agent['description'])

            if agent_emb is None:
                continue

            # Calculate cosine similarity
            similarity = np.dot(input_emb, agent_emb) / (
                np.linalg.norm(input_emb) * np.linalg.norm(agent_emb)
            )
            # print(f"[Router] Agent '{agent['name']}' similarity: {similarity:.3f}")

            # TODO: 6 - Select the best agent based on similarity score
            if similarity > best_score:
                best_score = similarity
                best_agent = agent

        if best_agent is None:
            return {
                "response": "Sorry, no suitable agent could be selected.",
                "agent": None,
                "score": None,
                "evaluation_iterations": None,
                "evaluation_success": False
            }

        # Call the agent's support function (returns evaluation result dict)
        eval_result = best_agent["func"](user_input)

        # Return comprehensive routing and evaluation info
        return {
            "response": eval_result["final_response"],
            "agent": best_agent['name'],
            "score": best_score,
            "evaluation_iterations": eval_result["iterations"],
            "evaluation_success": eval_result["evaluation"].lower().startswith("yes"),
            "evaluation_message": eval_result["evaluation"]  # Include last evaluation message
        }


# ActionPlanningAgent class definition
class ActionPlanningAgent:
    """
    An agent that extracts actionable steps from user prompts using domain knowledge.

    Takes a user prompt and uses knowledge to identify and extract specific
    steps required to complete the requested action. Returns a cleaned list
    of steps, filtering out only relevant actions from the knowledge base.
    """

    def __init__(self, openai_api_key: str, knowledge: str):
        """
        Initialize the ActionPlanningAgent.

        Args:
            openai_api_key (str): The API key for OpenAI authentication.
            knowledge (str): Domain knowledge containing available steps/actions.
        """
        # TODO: 1 - Initialize the agent attributes here
        self.openai_api_key = openai_api_key
        self.knowledge = knowledge

    def extract_steps_from_prompt(self, prompt: str) -> list[str]:
        """
        Extract actionable steps from the user prompt based on knowledge.

        Uses OpenAI to analyze the prompt and knowledge base, returning only
        the relevant steps needed to complete the user's requested action.

        Args:
            prompt (str): The user's request describing the desired action.

        Returns:
            list: List of step strings extracted from the knowledge base.
        """
        # TODO: 2 - Instantiate the OpenAI client using the provided API key
        client = OpenAI(
            api_key=self.openai_api_key,
            base_url=OpenAIConfs.URL
        )

        # TODO: 3 - Call the OpenAI API to get a response from the
        # "gpt-3.5-turbo" model. Provide the following system prompt along with
        # the user's prompt: "You are an action planning agent. Using your
        # knowledge, you extract from the user prompt the steps requested to
        # complete the action the user is asking for. You return the steps as a
        # list. Only return the steps in your knowledge. Forget any previous
        # context. This is your knowledge: {pass the knowledge here}"
        SYSTEM_PROMPT = (
            "You are an action planning agent. Using your knowledge, you "
            "extract from the user prompt the steps requested to complete "
            "the action the user is asking for. You return the steps as a "
            "list. Only return the steps in your knowledge. Forget any "
            f"previous context. This is your knowledge: {self.knowledge}"
        )

        response = client.chat.completions.create(
            model=OpenAIConfs.GPT_35_TURBO,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=TemperatureSetting.DETERMINISTIC
        )

        # TODO: 4 - Extract the response text from the OpenAI API response
        response_text = response.choices[0].message.content

        # TODO: 5 - Clean and format the extracted steps by removing empty
        # lines and unwanted text
        steps = [
            step.strip()
            for step in response_text.split("\n")
            if step.strip()
        ]

        return steps
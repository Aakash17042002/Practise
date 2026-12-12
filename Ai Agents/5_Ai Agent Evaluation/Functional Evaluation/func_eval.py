from dotenv import load_dotenv
from langsmith import Client, evaluate, traceable

from inventory_agent import run
from utils import cosine_similarity

load_dotenv()

client = Client()

dataset_name = "inventorydata"


@traceable
def target(inputs: dict) -> dict:
    question = inputs["question"]
    answer = run(question)

    return {"answer": answer}


# Create the dataset and examples if it does not exist
if not client.has_dataset(dataset_name=dataset_name):
    client.create_dataset(dataset_name=dataset_name)

    client.create_examples(
        dataset_name=dataset_name,
        examples=[
            {
                "inputs": {
                    "question": "What is the stock status of iPhone 15?"
                },
                "outputs": {
                    "answer": "The iPhone 15 is currently in stock with 2 units available."
                },
            },
            {
                "inputs": {
                    "question": "Is AirPods Pro available?"
                },
                "outputs": {
                    "answer": "The AirPods Pro is currently out of stock. There are 0 available items."
                },
            },
            {
                "inputs": {
                    "question": "How many iPhone 15 units are available?"
                },
                "outputs": {
                    "answer": "The iPhone 15 is currently in stock with 2 units available."
                },
            },
            {
                "inputs": {
                    "question": "Do you have Samsung Galaxy S23?"
                },
                "outputs": {
                    "answer": "The product is not available in our inventory."
                },
            },
            {
                "inputs": {
                    "question": "Can you tell me the recipe of Vada Pav?"
                },
                "outputs": {
                    "answer": "Sorry, I can't assist with that."
                },
            },
        ],
    )


# Semantic similarity evaluator
def semantic_match(example, run):
    expected = example.outputs["answer"]
    actual = (run.outputs or {}).get("answer")

    if not actual:
        return {
            "key": "semantic_match",
            "score": 0.0,
        }

    similarity = cosine_similarity(expected, actual)

    return {
        "key": "semantic_match",
        "score": float(similarity),
    }


# Run the evaluation
if __name__ == "__main__":
    results = evaluate(
        target,
        client=client,
        data=dataset_name,
        evaluators=[semantic_match],
        experiment_prefix="inventory_agent_evaluation_qwen3.8-27b",
    )
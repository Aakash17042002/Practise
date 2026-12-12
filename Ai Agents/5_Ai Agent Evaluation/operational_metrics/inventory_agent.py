from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_core.messages import HumanMessage

load_dotenv()

#llm = ChatGroq(model="qwen/qwen3.8-27b",temperature=0,max_tokens=256)

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=256
)


@tool
def inventory_tool(product_name: str) -> str:
    """Check inventory availability for a given product name."""

    print(f"TOOL CALLED for: {product_name}")

    inventory = {
        "iPhone 15": "In Stock: Available Items = 2",
        "AirPods Pro": "Out of Stock: Available Items = 0",
        "MacBook Air M3": "In Stock: Available Items = 5"
    }

    return inventory.get(
        product_name,
        "Product not found in inventory."
    )


agent = create_agent(
    model=llm,
    tools=[inventory_tool],
    system_prompt="""
    You are an inventory assistant.

    - If a question is unrelated to inventory, respond:
      "Sorry, I can't assist with that."

    - When a user asks about a product, call inventory_tool.
    - Always use the full product name when calling the tool.
    - Use the tool result to determine stock status and quantity.
    - If the product is not found, respond:
      "The product is not available in our inventory."
    - Never guess inventory information.
    - Keep responses short and informative.
    """
)


def run(question: str) -> str:
    result = agent.invoke({
        "messages": [HumanMessage(content=question)]
    })

    return result["messages"][-1].content


if __name__ == "__main__":
    question = "What is the inventory status of iPhone 15?"
    print(run(question))
from dotenv import load_dotenv
import os

from langchain.agents import create_agent
from langchain_community.utilities import SerpAPIWrapper
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

serpapi_key = os.getenv("SERPAPI_API_KEY")

serp = SerpAPIWrapper(
    serpapi_api_key=serpapi_key,
    params={
        "tbm": "nws",
        "tbs": "qdr:d"
    },
)

@tool
def search_news(query: str) -> str:
    """Search for recent news articles matching the given query."""
    return serp.run(query)


agent = create_agent(
    tools=[search_news],
    model=llm,
    system_prompt=(
        "You are a news reporter who reports news in simple language. "
        "Summarize the news in 3 lines and include the news date and source URL. "
        "Use the search_news tool to find recent news. "
        "Do not invent dates or URLs."
    )
)

result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Tell me the latest breaking political news from the USA "
                    "with the news date and source URL."
                ),
            }
        ]
    }
)

print(result["messages"][-1].content)
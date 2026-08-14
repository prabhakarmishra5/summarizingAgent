from pathlib import Path
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from tools.web_search import search_and_fetch_webpage
from utils.prompt_loader import load_prompt

load_dotenv()



def create_web_research_agent():
    """Create and return the web research agent."""

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )

    system_prompt = load_prompt(
        "web_research_agent_prompt.txt"
    )

    agent = create_agent(
        model=llm,
        tools=[
            search_and_fetch_webpage,
        ],
        system_prompt=system_prompt,
)

    return agent

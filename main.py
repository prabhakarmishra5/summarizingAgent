from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from tools.web_search import search_and_fetch_webpage

#print("TOOL:", search_and_fetch_webpage)

load_dotenv()


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
)


agent = create_agent(
    model=llm,
    tools=[search_and_fetch_webpage],
    system_prompt="""
You are a research assistant.

You have access to a web search tool called
search_and_fetch_webpage.

Use this tool whenever you need information from
the internet.

Do not claim that you searched the internet unless
you actually used the tool.
""",
)


response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What are the main features of MongoDB Atlas?",
            }
        ]
    }
)


print(response["messages"][-1].content)
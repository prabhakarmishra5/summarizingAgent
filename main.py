from agents.web_research_agent import create_web_research_agent


def main():
    agent = create_web_research_agent()

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What are the main features of LangChain?",
                }
            ]
        }
    )

    print(response["messages"][-1].content)


if __name__ == "__main__":
    main()
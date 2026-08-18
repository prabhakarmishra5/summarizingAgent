from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from models.web_document import WebDocument
from utils.prompt_loader import load_prompt

load_dotenv()

def normalize_web_content(raw_content: str, source_url: str) -> WebDocument:

    web_research_agent_model = os.getenv("WEB_RESEARCH_AGENT_MODEL")
    temperature_normalizer = float(os.getenv("TEMPRATURE_NORMALIZER", 0.7))

    if not web_research_agent_model:
        raise ValueError("WEB_RESEARCH_AGENT_MODEL is not configured")
    if not temperature_normalizer:
        raise ValueError("TEMPRATURE_NORMALIZER is not configured")
    

    llm = ChatOpenAI(
        model_name=web_research_agent_model, 
        temperature=temperature_normalizer
    )

    structured_llm = llm.with_structured_output(WebDocument)

    prompt = load_prompt("content_normalizer.txt")

    response = structured_llm.invoke(
        f"""
        {prompt},
        source_url: {source_url},
        raw_web_content: {raw_content}
        """
    )

    return response
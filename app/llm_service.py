import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

from app.prompts import PROMPT_MAP

load_dotenv()




llm=ChatOpenAI(model="gpt-4.1-nano",temperature=0,api_key=os.environ["OPENAI_API_KEY"],base_url="https://models.inference.ai.azure.com")



 
parser = StrOutputParser()

def _build_chain(action: str):
    prompt = PromptTemplate(input_variables=["text"], template=PROMPT_MAP[action])
    return prompt | llm | parser
 
 
def process_text(action: str, text: str) -> str:
    """Run a single action and return the result."""
    if action not in PROMPT_MAP:
        raise ValueError(f"Invalid action: {action}")
    return _build_chain(action).invoke({"text": text})
 
 
def process_all(text: str) -> dict:
    """
    Run all three tasks in parallel using RunnableParallel
    and return a dict with all results.
    """
    parallel_chain = RunnableParallel(
        summarize=_build_chain("summarize"),
        rewrite=_build_chain("rewrite"),
        grammar_correction=_build_chain("grammar_correction"),
    )
    return parallel_chain.invoke({"text": text})
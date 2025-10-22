from crewai import Agent, LLM

from tools.stock_research_tool import get_stock_price

# initialize the llm
llm = LLM(
    model="openai/gpt-oss-120b ",
    temperature=0.0
)
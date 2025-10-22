from crewai import Agent, LLM

llm = LLM(
    model="openai/gpt-oss-120b",
    temperature=0
)
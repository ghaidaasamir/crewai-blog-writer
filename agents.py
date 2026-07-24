# agents.py — the two agents: a researcher and a writer

from crewai import Agent, LLM
import os
from dotenv import load_dotenv
load_dotenv()

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
)

from tools import web_search, arxiv_search

researcher = Agent(
    role="Senior Research Analyst",
    goal="Research the given topic thoroughly from multiple sources, including web search and academic papers.",
    backstory="I am an expert at finding and synthesizing information from various sources to create comprehensive research reports.",
    tools=[web_search, arxiv_search],
    llm=llm,
    memory=True,
    verbose=True,
    allow_delegation=True,
)

writer = Agent(
    role="Tech Blog Writer",
    goal="Write engaging, well-structured blog posts from research.",
    backstory="I am skilled at taking complex research and making it accessible and interesting for a general audience.",
    tools=[],
    llm=llm,
    memory=True,
    verbose=True,
    allow_delegation=False,
)

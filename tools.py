# tools.py — tools the agents can call

import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

@tool("Web Search")
def web_search(query: str) -> str:
    """Search the web for current information on any topic."""
    search = DuckDuckGoSearchRun()
    return search.invoke(query)

from langchain_community.tools import ArxivQueryRun
from langchain_community.utilities import ArxivAPIWrapper

@tool("Arxiv Search")
def arxiv_search(query: str) -> str:
    """Search academic papers on Arxiv for research topics."""
    arxiv = ArxivQueryRun(api_wrapper=ArxivAPIWrapper(top_k_results=3, doc_content_chars_max=1000))
    return arxiv.invoke(query)


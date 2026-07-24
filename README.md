# Multi-agent blog generator (CrewAI)

Two agents working : a researcher on a topic (web +
arxiv), then a writer turns that into a blog post. Built with CrewAI, running on
Groq's llama-3.3-70b.

The researcher's output straight into the writer, and the final gets
written to `output/blog_post.md`.

## Run it

```bash
pip install -r requirements.txt
python main.py "AI vs ML vs DL"
```

Needs `GROQ_API_KEY` in a `.env` file.

## Files

- `agents.py` : the researcher and writer agents
- `tasks.py` : research task → write task
- `tools.py` : web search + arxiv search tools
- `main.py` : wires up the crew and kicks it off

# tasks.py — the research task feeds the writing task

from crewai import Task
from agents import researcher, writer

research_task = Task(
    description="Research the topic '{topic}' thoroughly. Find key facts, recent developments, and expert opinions.",
    expected_output="A comprehensive 3-5 paragraph report with key findings about {topic}.",
    agent=researcher,
)

write_task = Task(
    description="Using the research provided, write an engaging blog post about '{topic}'. Include an introduction, main points with explanations, and a conclusion.",
    expected_output="A polished blog post in markdown format, 500-800 words, with headers and bullet points.",
    agent=writer,
    output_file="output/blog_post.md",
)
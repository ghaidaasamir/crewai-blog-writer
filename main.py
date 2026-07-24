# main.py — run the crew
#
# python main.py "AI VS ML VS DL"

import sys
import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"] = "NA"

from crewai import Crew, Process
from agents import researcher, writer
from tasks import research_task, write_task

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    memory=False,
    cache=True,
    verbose=True,
)

def main():
    topic = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "AI VS ML VS DL vs Data Science"

    print(f"\nGenerating blog post about: '{topic}'")
    print("=" * 50)

    result = crew.kickoff(inputs={"topic": topic})
    print("\n" + "=" * 50)
    print("Blog post generated! Check output/blog_post.md")
    print(result)


if __name__ == "__main__":
    main()

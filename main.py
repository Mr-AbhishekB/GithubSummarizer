import asyncio
from models import GitHubProject
from agent import get_project_summary

async def main():
    my_project= GitHubProject(
        owner="Digvijay6",
        repo_name="Multi-Model-Agentic-Rag"
    )

    print(f"Scout is heading to GitHub to check out {my_project.repo_name}\n")

    summary= await get_project_summary(my_project)

    print("\n--- AI RESEARCH SUMMARY ---")
    print(summary)

if __name__ == "__main__":
    asyncio.run(main())
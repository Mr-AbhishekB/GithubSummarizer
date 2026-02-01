import httpx
import os
from models import GitHubProject
from dotenv import load_dotenv
from groq import AsyncGroq

load_dotenv()
client= AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

async def get_project_summary(project: GitHubProject)->str:
    url= f"https://api.github.com/repos/{project.owner}/{project.repo_name}/readme"

    print(f"{url}\n")

    async with httpx.AsyncClient() as client_http:
        headers={"Accept": "application/vnd.github.raw+json"}
        response= await client_http.get(url,headers=headers)
        if response.status_code!=200:
            return "Could not find a README for this project"

        readme_text= response.text[:2000]

        prompt= f"Summarize the  github readme for a developer in 3 bullet points :{readme_text}"

        ai_response= await client.chat.completions.create(
            messages= [{"role": "user", "content": prompt}],
            model= "llama-3.1-8b-instant",
        )
        
        return ai_response.choices[0].message.content
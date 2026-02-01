from pydantic import BaseModel

class GitHubProject(BaseModel):
    owner: str
    repo_name: str
    description: str= ""
from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import requests
import os

app = FastAPI()

# Define Bearer token security scheme
security = HTTPBearer()

# Tokens from environment variables
API_TOKEN = os.getenv("API_TOKEN")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

@app.get("/github-apii")
async def call_github_api(credentials: HTTPAuthorizationCredentials = Security(security)):
    # Validate API token for this service
    if not API_TOKEN:
        raise HTTPException(status_code=500, detail="Server API token not configured")
    if credentials.scheme != "Bearer" or credentials.credentials != API_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid or missing API token")
    
    # Validate GitHub PAT
    if not GITHUB_TOKEN:
        raise HTTPException(status_code=400, detail="GitHub token not configured")
    
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    # Call GitHub API (fetch user details)
    response = requests.get("https://api.github.com/user", headers=headers)
    
    if response.status_code == 200:
        return {"message": "Reached the API, authentication successful"}
    else:
        raise HTTPException(status_code=response.status_code, detail="GitHub API call failed")
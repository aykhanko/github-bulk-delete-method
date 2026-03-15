import requests
import os
import time
import yaml
from dotenv import load_dotenv

# Get the project root (one level up from this script)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))

# Load .env from root directory
load_dotenv(os.path.join(ROOT_DIR, '.env'))
TOKEN = os.getenv("GITHUB_TOKEN")
DELAY = float(os.getenv("DELAY", "0"))  # Optional delay in seconds

if not TOKEN or TOKEN == "your_github_token_here":
    raise ValueError("GITHUB_TOKEN is not set. Please set it in your .env file.")

headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json"
}

# Look for repos.yaml in root, then in scripts/
repos_file = os.path.join(ROOT_DIR, "repos.yaml")
if not os.path.exists(repos_file):
    repos_file = os.path.join(SCRIPT_DIR, "repos.yaml")

with open(repos_file) as f:
    data = yaml.safe_load(f)
    repos = data.get("repos", [])

for repo in repos:
    repo = repo.strip()
    if not repo:
        continue
    path = repo.replace("https://github.com/", "")
    url = f"https://api.github.com/repos/{path}"
    print(f"Deleting {path} ...")
    r = requests.delete(url, headers=headers)
    if r.status_code == 204:
        print("Deleted successfully")
    else:
        print("Error:", r.text)
    if DELAY > 0:
        print(f"Waiting {DELAY} seconds before next request...")
        time.sleep(DELAY)

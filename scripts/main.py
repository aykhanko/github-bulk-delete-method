import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")

if not TOKEN or TOKEN == "your_github_token_here":
    raise ValueError("GITHUB_TOKEN is not set. Please set it in your .env file.")

headers = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json"
}


repos_file = "repos.txt"
if not os.path.exists(repos_file):
    # Try scripts/repos.txt if not found in root
    repos_file = os.path.join("scripts", "repos.txt")

with open(repos_file) as f:
    repos = f.readlines()

for repo in repos:
    repo = repo.strip()
    if not repo:
        import requests
        import os
        import time
        from dotenv import load_dotenv

        load_dotenv()
        TOKEN = os.getenv("GITHUB_TOKEN")
        DELAY = float(os.getenv("DELAY", "0"))  # Optional delay in seconds

        if not TOKEN or TOKEN == "your_github_token_here":
            raise ValueError("GITHUB_TOKEN is not set. Please set it in your .env file.")

        headers = {
            "Authorization": f"token {TOKEN}",
            "Accept": "application/vnd.github+json"
        }

        repos_file = "repos.txt"
        if not os.path.exists(repos_file):
            # Try scripts/repos.txt if not found in root
            repos_file = os.path.join("scripts", "repos.txt")

        with open(repos_file) as f:
            repos = f.readlines()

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
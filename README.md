# GitHub Bulk Delete Method

This script is used to bulk delete GitHub repositories listed in the `repos.yaml` file (YAML format).

## Setup and Usage

### 1. Create and activate a virtual environment

Windows:
```
python -m venv venv
venv\Scripts\activate
```
Linux/macOS:
```
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies
```
pip install -r requirements.txt
```


### 3. Obtain a GitHub Personal Access Token
1. Log in to your GitHub account.
2. Go to the [Personal Access Tokens page](https://github.com/settings/tokens).
3. Click "Generate new token".
4. Give your token a name and select the following permissions:
	- **repo**
	- **delete_repo** (Delete repositories)
5. Generate the token and copy it.

### 4. Create the .env file
Copy the `.env.example` file and rename it to `.env`:
```
cp .env.example .env
```
Then, replace the value of `GITHUB_TOKEN` in the `.env` file with your own token.

### 5. Prepare the `repos.yaml` file
Create a `repos.yaml` file in the following format:
```yaml
repos:
	- https://github.com/username/repo1
	- https://github.com/username/repo2
```

### 6. Run the script
```
python main.py
```

## Note
- Never share your token with anyone.
- Deleted repositories cannot be recovered!

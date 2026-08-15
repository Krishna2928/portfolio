import os
import requests

token = os.environ.get("GITHUB_TOKEN")
if not token:
    raise SystemExit("Set GITHUB_TOKEN first: export GITHUB_TOKEN=your_token")

headers = {"Authorization": f"Bearer {token}"}
url = "https://api.github.com/repos/mkdocs/mkdocs/issues"

response = requests.get(url, headers=headers)
response.raise_for_status()

issues = response.json()
for issue in issues[:5]:
    print(f"#{issue['number']}: {issue['title']}")

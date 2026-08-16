# GitHub Issues API Reference

A reference for four endpoints on GitHub's REST API, documented and verified by hand. Every request below was actually run, and every example response is real output, not invented.

## Authentication

All requests use a Bearer token in the Authorization header:

```
Authorization: Bearer YOUR_GITHUB_TOKEN
```

**Note:** unauthenticated requests are capped at 60/hour; authenticated requests get 5,000/hour. Always authenticate, even for read-only calls.

## List repository issues

```
GET https://api.github.com/repos/{owner}/{repo}/issues
```

Example:
```bash
curl -H "Authorization: Bearer YOUR_GITHUB_TOKEN" \
  https://api.github.com/repos/mkdocs/mkdocs/issues
```

**Note:** this endpoint returns both issues and pull requests. GitHub internally treats a pull request (PR) as a special kind of issue. Any item with a `pull_request` field in the response is a PR, not a true issue. To get only real issues, use the Search API instead: `GET /search/issues?q=repo:{owner}/{repo}+is:issue+is:open`.

## Get a single issue

```
GET https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}
```

Example:
```bash
curl -H "Authorization: Bearer YOUR_GITHUB_TOKEN" \
  https://api.github.com/repos/mkdocs/mkdocs/issues/4167
```

Response (trimmed to relevant fields):
```json
{
  "number": 4167,
  "title": "Searching for words that match Python keywords won't return anything",
  "state": "open",
  "comments": 1,
  "created_at": "2026-07-26T03:46:13Z",
  "html_url": "https://github.com/mkdocs/mkdocs/issues/4167"
}
```

## Create an issue

```
POST https://api.github.com/repos/{owner}/{repo}/issues
```

Request body:
```json
{
  "title": "Test issue for portfolio API documentation",
  "body": "Created via Postman while building the API reference doc artifact."
}
```

Example:
```bash
curl -X POST \
  -H "Authorization: Bearer YOUR_GITHUB_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test issue for portfolio API documentation","body":"Created via Postman while building the API reference doc artifact."}' \
  https://api.github.com/repos/Krishna2928/portfolio/issues
```

Returns `201 Created` on success, with the full new issue object, including a real `number` that you'll need for any follow-up request.

## Close an issue

```
PATCH https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}
```

Request body:
```json
{
  "state": "closed"
}
```

Example:
```bash
curl -X PATCH \
  -H "Authorization: Bearer YOUR_GITHUB_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"state":"closed"}' \
  https://api.github.com/repos/Krishna2928/portfolio/issues/1
```

Returns `200 OK`, not `201`, which is reserved for creation. The response shows `state` as `"closed"` and `closed_at` populated with a real timestamp instead of `null`.

## Code samples

The examples below implement the same list-issues request as working code, in Python and in JavaScript, rather than just documenting the request shape.

### Python

```python
import os
import requests

token = os.environ.get("GITHUB_TOKEN")
headers = {"Authorization": f"Bearer {token}"}
url = "https://api.github.com/repos/mkdocs/mkdocs/issues"

response = requests.get(url, headers=headers)
response.raise_for_status()

issues = response.json()
for issue in issues[:5]:
    print(f"#{issue['number']}: {issue['title']}")
```

Real output from running this script:
```
#4208: fix: dedent PathSpec config values before compiling patterns
#4207: fix: give a clean error when the dev server fails to bind
#4167: Searching for words that match Python keywords won't return anything
#4164: docs: hyphenate "third-party" and improve punctuation in README
#4162: fix: handle SIGTERM in serve command to clean up temp site_dir
```

### JavaScript

```javascript
const token = process.env.GITHUB_TOKEN;
const url = "https://api.github.com/repos/mkdocs/mkdocs/issues";

const response = await fetch(url, {
  headers: { Authorization: `Bearer ${token}` }
});

const issues = await response.json();
issues.slice(0, 5).forEach(issue => {
  console.log(`#${issue.number}: ${issue.title}`);
});
```

Real output from running this script:
```
#4208: fix: dedent PathSpec config values before compiling patterns
#4207: fix: give a clean error when the dev server fails to bind
#4167: Searching for words that match Python keywords won't return anything
#4164: docs: hyphenate "third-party" and improve punctuation in README
#4162: fix: handle SIGTERM in serve command to clean up temp site_dir
```

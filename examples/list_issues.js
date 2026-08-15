const token = process.env.GITHUB_TOKEN;
const url = "https://api.github.com/repos/mkdocs/mkdocs/issues";

const response = await fetch(url, {
  headers: { Authorization: `Bearer ${token}` }
});

const issues = await response.json();
issues.slice(0, 5).forEach(issue => {
  console.log(`#${issue.number}: ${issue.title}`);
});

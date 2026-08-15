# Try the API

This renders the OpenAPI spec as an interactive reference. GET requests can be run directly from this page. POST and PATCH are fully documented here, but not live-testable — making those actually executable would mean giving write access to a real GitHub repository to anyone who visits this page, which isn't something this site does.

To try a GET request yourself: click "Try it out" on an endpoint below, fill in `mkdocs` for both `owner` and `repo`, then click "Execute."

<swagger-ui src="openapi.yaml"/>

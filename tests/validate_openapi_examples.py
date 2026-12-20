"""Check that the API documentation matches the OpenAPI spec.

The spec (docs/openapi.yaml) is the source of truth. This script fails when
docs/api-reference.md drifts from it. It checks six things:

1. The spec is a valid OpenAPI document.
2. Every endpoint shown in the docs (for example,
   POST https://api.github.com/repos/{owner}/{repo}/issues) exists in the
   spec with the same method and path.
3. Every JSON request body in the docs, and every curl -d body, is valid
   against the request schema in the spec. A field that the spec does not
   define also fails, because it means the docs and spec disagree.
4. Every JSON response example in the docs is valid against the response
   schema in the spec.
5. Every operation in the spec is documented in the reference, and defines a
   response schema.
6. Live check: when a GITHUB_TOKEN is set, the read-only (GET) operations are
   called against the real API, and the real responses must match the spec.
   This catches the API changing underneath the docs. Operations that create
   or change data are never called.
"""
import json
import os
import re
import sys
from pathlib import Path

import requests
import yaml
from openapi_schema_validator import OAS30Validator
from openapi_spec_validator import validate as validate_spec

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "docs" / "openapi.yaml"
REFERENCE_PATH = ROOT / "docs" / "api-reference.md"
METHODS = ("get", "post", "put", "patch", "delete")
API_BASE = os.environ.get("DOCS_API_BASE", "https://api.github.com")

ENDPOINT = re.compile(
    r"^(GET|POST|PUT|PATCH|DELETE) https://api\.github\.com(/\S+)$", re.MULTILINE
)
CURL = re.compile(r"```bash\n(curl .*?)```", re.DOTALL)
REQUEST_BODY = re.compile(r"Request body:\s*\n```json\n(.*?)```", re.DOTALL)
RESPONSE_BODY = re.compile(r"Response[^\n]*:\s*\n```json\n(.*?)```", re.DOTALL)


def load_spec():
    return yaml.safe_load(SPEC_PATH.read_text(encoding="utf-8"))


def deref(node, spec):
    """Replace every $ref in a schema with the schema it points to."""
    if isinstance(node, dict):
        if "$ref" in node:
            target = spec
            for part in node["$ref"].lstrip("#/").split("/"):
                target = target[part]
            return deref(target, spec)
        return {key: deref(value, spec) for key, value in node.items()}
    if isinstance(node, list):
        return [deref(item, spec) for item in node]
    return node


def path_regex(template: str) -> re.Pattern:
    """Turn /repos/{owner}/{repo}/issues into a regex for a concrete URL path."""
    parts = re.split(r"(\{[^}]+\})", template)
    return re.compile(
        "".join("[^/]+" if p.startswith("{") else re.escape(p) for p in parts)
    )


def find_operation(spec, method: str, concrete_path: str):
    """Return (template, operation) for a method and a concrete or templated path."""
    for template, item in spec["paths"].items():
        if template == concrete_path or path_regex(template).fullmatch(concrete_path):
            op = item.get(method.lower())
            if op:
                return template, op
    return None, None


def body_errors(schema: dict, body) -> list:
    errors = [e.message for e in OAS30Validator(schema).iter_errors(body)]
    known = set(schema.get("properties", {}))
    if isinstance(body, dict) and known:
        for field in body:
            if field not in known:
                errors.append(f"field '{field}' is not defined in the spec")
    return errors


def response_errors(schema: dict, body) -> list:
    """Validate a response. Extra fields are fine: the schema is a trimmed view."""
    return [e.message for e in OAS30Validator(schema).iter_errors(body)]


def request_schema(op, spec):
    content = op.get("requestBody", {}).get("content", {}).get("application/json", {})
    schema = content.get("schema")
    return deref(schema, spec) if schema else None


def response_schema(op, spec):
    """Return the success response schema (200 or 201), or None."""
    for code in ("200", "201"):
        response = op.get("responses", {}).get(code)
        if response:
            content = response.get("content", {}).get("application/json", {})
            schema = content.get("schema")
            return deref(schema, spec) if schema else None
    return None


def live_get(path: str, token: str):
    headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}"}
    return requests.get(API_BASE + path, headers=headers, timeout=30)


def live_checks(spec, token: str, failures: list) -> int:
    """Call the read-only operations on the real API and validate the responses."""
    checks = 0
    list_path = "/repos/{owner}/{repo}/issues"
    single_path = "/repos/{owner}/{repo}/issues/{issue_number}"
    owner = repo = "mkdocs"  # the repository the docs use in every GET example
    list_op = spec["paths"][list_path]["get"]
    single_op = spec["paths"][single_path]["get"]

    checks += 1
    url = f"/repos/{owner}/{repo}/issues"
    reply = live_get(url, token)
    if reply.status_code != 200:
        failures.append(f"live GET {url} returned {reply.status_code}, not 200")
        return checks
    issues = reply.json()
    schema = response_schema(list_op, spec)
    for err in {e for e in response_errors(schema, issues)}:
        failures.append(f"live GET {list_path}: {err}")
    if not issues:
        failures.append(f"live GET {list_path} returned no issues to test with")
        return checks

    checks += 1
    url = f"/repos/{owner}/{repo}/issues/{issues[0]['number']}"
    reply = live_get(url, token)
    if reply.status_code != 200:
        failures.append(f"live GET {url} returned {reply.status_code}, not 200")
        return checks
    schema = response_schema(single_op, spec)
    for err in response_errors(schema, reply.json()):
        failures.append(f"live GET {single_path}: {err}")
    return checks


def main() -> int:
    failures = []
    checks = 0

    spec = load_spec()
    try:
        validate_spec(spec)
        checks += 1
    except Exception as exc:  # the validator raises several error types
        failures.append(f"openapi.yaml is not a valid OpenAPI document: {exc}")

    text = REFERENCE_PATH.read_text(encoding="utf-8")
    sections = re.split(r"^## ", text, flags=re.MULTILINE)[1:]
    documented = set()

    for section in sections:
        heading = section.splitlines()[0].strip()
        endpoint = ENDPOINT.search(section)
        if not endpoint:
            continue
        method, path = endpoint.group(1), endpoint.group(2)
        checks += 1
        template, op = find_operation(spec, method, path)
        if op is None:
            failures.append(
                f"'{heading}': {method} {path} is not in the spec (docs and spec disagree)"
            )
            continue
        documented.add((method.lower(), template))
        schema = request_schema(op, spec)

        for raw in REQUEST_BODY.findall(section):
            checks += 1
            if schema is None:
                failures.append(f"'{heading}': the docs show a request body but the spec defines none")
                continue
            try:
                body = json.loads(raw)
            except json.JSONDecodeError as exc:
                failures.append(f"'{heading}': request body is not valid JSON ({exc})")
                continue
            for err in body_errors(schema, body):
                failures.append(f"'{heading}': request body: {err}")

        for raw in RESPONSE_BODY.findall(section):
            checks += 1
            r_schema = response_schema(op, spec)
            if r_schema is None:
                failures.append(f"'{heading}': the docs show a response but the spec defines no response schema")
                continue
            try:
                body = json.loads(raw)
            except json.JSONDecodeError as exc:
                failures.append(f"'{heading}': response example is not valid JSON ({exc})")
                continue
            for err in response_errors(r_schema, body):
                failures.append(f"'{heading}': response example: {err}")

        for command in CURL.findall(section):
            checks += 1
            method_match = re.search(r"-X\s+(\w+)", command)
            curl_method = method_match.group(1) if method_match else "GET"
            url_match = re.search(r"https://api\.github\.com(/[^\s'\"\\]+)", command)
            if not url_match:
                failures.append(f"'{heading}': a curl example has no api.github.com URL")
                continue
            c_template, c_op = find_operation(spec, curl_method, url_match.group(1))
            if c_op is None:
                failures.append(
                    f"'{heading}': curl {curl_method} {url_match.group(1)} is not in the spec"
                )
                continue
            data = re.search(r"-d\s+'(.*?)'", command, re.DOTALL)
            c_schema = request_schema(c_op, spec)
            if data and c_schema:
                try:
                    body = json.loads(data.group(1))
                except json.JSONDecodeError as exc:
                    failures.append(f"'{heading}': curl -d body is not valid JSON ({exc})")
                    continue
                for err in body_errors(c_schema, body):
                    failures.append(f"'{heading}': curl -d body: {err}")

    for template, item in spec["paths"].items():
        for method in METHODS:
            if method in item:
                checks += 2
                if (method, template) not in documented:
                    failures.append(
                        f"{method.upper()} {template} is in the spec but not documented "
                        "in api-reference.md"
                    )
                if response_schema(item[method], spec) is None:
                    failures.append(
                        f"{method.upper()} {template} has no response schema in the spec"
                    )

    token = os.environ.get("GITHUB_TOKEN")
    if token:
        try:
            checks += live_checks(spec, token, failures)
        except requests.RequestException as exc:
            failures.append(f"live check could not reach the API: {exc}")
        live = "including live checks against the real API"
    else:
        live = "live checks skipped: no GITHUB_TOKEN set"

    for failure in failures:
        print(f"FAIL {failure}")
    if not failures:
        print(f"PASS all {checks} checks: docs match docs/openapi.yaml ({live})")
    else:
        print(f"\n{len(failures)} problem(s) found in {checks} checks ({live})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

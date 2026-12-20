"""Check that the API documentation matches the OpenAPI spec.

The spec (docs/openapi.yaml) is the source of truth. This script fails when
docs/api-reference.md drifts from it. It checks four things:

1. The spec is a valid OpenAPI document.
2. Every endpoint shown in the docs (for example,
   POST https://api.github.com/repos/{owner}/{repo}/issues) exists in the
   spec with the same method and path.
3. Every JSON request body in the docs, and every curl -d body, is valid
   against the request schema in the spec. A field that the spec does not
   define also fails, because it means the docs and spec disagree.
4. Every operation in the spec is documented in the reference.

It does not check response bodies, because the spec does not define response
schemas yet.
"""
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft7Validator
from openapi_spec_validator import validate as validate_spec

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "docs" / "openapi.yaml"
REFERENCE_PATH = ROOT / "docs" / "api-reference.md"
METHODS = ("get", "post", "put", "patch", "delete")

ENDPOINT = re.compile(
    r"^(GET|POST|PUT|PATCH|DELETE) https://api\.github\.com(/\S+)$", re.MULTILINE
)
CURL = re.compile(r"```bash\n(curl .*?)```", re.DOTALL)
REQUEST_BODY = re.compile(r"Request body:\s*\n```json\n(.*?)```", re.DOTALL)


def load_spec():
    return yaml.safe_load(SPEC_PATH.read_text(encoding="utf-8"))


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
    errors = [e.message for e in Draft7Validator(schema).iter_errors(body)]
    known = set(schema.get("properties", {}))
    if isinstance(body, dict):
        for field in body:
            if known and field not in known:
                errors.append(f"field '{field}' is not defined in the spec")
    return errors


def request_schema(op):
    content = op.get("requestBody", {}).get("content", {}).get("application/json", {})
    return content.get("schema")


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
        schema = request_schema(op)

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
            c_schema = request_schema(c_op)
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
                checks += 1
                if (method, template) not in documented:
                    failures.append(
                        f"{method.upper()} {template} is in the spec but not documented "
                        "in api-reference.md"
                    )

    for failure in failures:
        print(f"FAIL {failure}")
    if not failures:
        print(f"PASS all {checks} checks: docs match docs/openapi.yaml")
    else:
        print(f"\n{len(failures)} problem(s) found in {checks} checks")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

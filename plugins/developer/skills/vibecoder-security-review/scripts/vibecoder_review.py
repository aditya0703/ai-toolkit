#!/usr/bin/env python3
"""Dependency-free, conservative OWASP triage scanner for a checkout."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path


TEXT_EXTS = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".rb", ".php", ".go", ".java", ".json", ".yml", ".yaml", ".toml", ".ini", ".conf", ".env", ".html", ".md", ".txt"}
CODE_EXTS = {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".rb", ".php", ".go", ".java"}
SKIP_PARTS = {".git", "node_modules", "dist", "preview", ".venv"}
DOC_PARTS = {".md", ".txt"}
TEST_PARTS = {"test", "tests", "fixtures", "__tests__"}


@dataclass(frozen=True)
class Finding:
    severity: str
    category: str
    title: str
    path: str
    line: int | None
    evidence: str
    fix: str


def files(root: Path) -> list[Path]:
    try:
        raw = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True).stdout
        paths = [root / x for x in raw.decode().split("\0") if x]
    except (OSError, subprocess.CalledProcessError):
        paths = [p for p in root.rglob("*") if p.is_file()]
    return [p for p in paths if p.suffix.lower() in TEXT_EXTS and not SKIP_PARTS.intersection(p.parts)]


def is_fixture(path: Path) -> bool:
    return path.suffix.lower() in DOC_PARTS or path.name.startswith("test") or bool(TEST_PARTS.intersection(path.parts))


def add(out: list[Finding], root: Path, severity: str, category: str, title: str, path: Path, line: int | None, evidence: str, fix: str) -> None:
    out.append(Finding(severity, category, title, str(path.relative_to(root)), line, evidence[:240], fix))


def scan(root: Path) -> list[Finding]:
    out: list[Finding] = []
    secret_file = re.compile(r"(^|/)(\.env(?!\.example)|\.dev\.vars|private\.txt)$", re.I)
    secret_value = re.compile(r"(?:api[_-]?key|client[_-]?secret|private[_-]?key|password|passwd|access[_-]?token|auth[_-]?token)\s*[:=]\s*([\"'])(?!\s*(?:\$\{|process\.env|env\.|os\.getenv|your[-_ ]|replace[-_ ]|example|placeholder|test[-_ ]?secret|dummy|redacted))[^\"']+\1", re.I)
    private_key = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")
    patterns = [
        ("HIGH", "injection", "Dynamic SQL or shell construction", re.compile(r"(?:prepare|query|execute|raw)\s*\(\s*[`\"']\s*(?:SELECT|INSERT|UPDATE|DELETE)\b[^\n]*(?:\$\{\s*(?:user|input|term|name|query|param|request|email|id|path|file|host)\b|%\s*(?:\w+|\()|\.format\s*\(|\+\s*(?:user|input|term|name|query|param|request)\b)|(?<![.\w])(?:exec|system|popen|spawn)\s*\([^\n]*(?:\$\{|\+\s*(?:user|input|name|path|file|host)\b)", re.I), "Use parameterized queries or argument arrays; do not pass user-controlled text to a shell."),
        ("MEDIUM", "xss", "Raw HTML sink", re.compile(r"(?:\.innerHTML\s*=\s*(?!['\"])|\.outerHTML\s*=\s*(?!['\"])|document\.write\s*\(|dangerouslySetInnerHTML)", re.I), "Prefer textContent or framework escaping; sanitize HTML before rendering untrusted content."),
        ("HIGH", "code-execution", "Dynamic code execution", re.compile(r"(?<![.\w])(?:eval|exec|system|popen)\s*\(|new\s+Function\s*\(|yaml\.load\s*\(", re.I), "Remove dynamic execution or use a narrowly allowlisted, safe data parser."),
        ("HIGH", "auth", "Test or debug authentication bypass", re.compile(r"(?:X-Test-Auth|X-Debug-Auth|(?:if|&&|\|\|)[^\n]*(?:bypass|debug[-_ ]?login|test[-_ ]?admin))", re.I), "Remove the bypass or guard it with a production-impossible build and server-side authorization."),
        ("MEDIUM", "hygiene", "Wildcard CORS policy", re.compile(r"(?:Access-Control-Allow-Origin|origin)\s*[:=].*['\"]\*['\"]", re.I), "Allow only the required origins and never combine wildcard origins with credentials."),
    ]
    for path in files(root):
        rel = str(path.relative_to(root))
        if secret_file.search(rel):
            add(out, root, "HIGH", "secrets", "Tracked secret-bearing file", path, None, "A likely environment or private file is tracked.", "Remove it from version control and move values to the deployment secret store.")
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        text = "\n".join(lines)
        if private_key.search(text):
            add(out, root, "CRITICAL", "secrets", "Private key material in source", path, next(i for i, x in enumerate(lines, 1) if private_key.search(x)), "A private-key header is present.", "Revoke and rotate the key, remove it from history, and use a secret manager.")
        if not is_fixture(path):
            for n, line in enumerate(lines, 1):
                if secret_value.search(line):
                    add(out, root, "HIGH", "secrets", "Credential-like value in source", path, n, "A credential-shaped assignment contains a literal value.", "Use an environment variable or platform secret; never ship it to the client bundle.")
        if path.suffix.lower() not in CODE_EXTS:
            continue
        for severity, category, title, rx, fix in patterns:
            for n, line in enumerate(lines, 1):
                if rx.search(line) and not is_fixture(path):
                    if category == "xss":
                        html_assignment = re.search(r"\.(?:innerHTML|outerHTML)\s*=\s*(.*)", line, re.I)
                        if html_assignment and html_assignment.group(1).lstrip().startswith(("'", '"')):
                            continue
                    add(out, root, severity, category, title, path, n, line.strip(), fix)
    package, lock = root / "package.json", root / "package-lock.json"
    if package.is_file() and lock.is_file():
        try:
            version = json.loads(package.read_text()).get("version")
            locked = json.loads(lock.read_text()).get("packages", {}).get("", {}).get("version")
            if version and locked and version != locked:
                add(out, root, "LOW", "dependencies", "Package manifest and lockfile versions differ", lock, 3, f"package.json is {version}; package-lock.json is {locked}.", "Regenerate and commit the lockfile with the release version.")
        except (OSError, json.JSONDecodeError):
            pass
    for workflow in root.glob(".github/workflows/*"):
        if workflow.suffix not in {".yml", ".yaml"}:
            continue
        for n, line in enumerate(workflow.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "--ignore-vuln" in line:
                add(out, root, "MEDIUM", "dependencies", "Dependency advisory is suppressed in CI", workflow, n, line.strip(), "Keep an explicit owner, reason, and expiry for the exception, and remove it when the dependency fix is available.")
    for sessions in root.rglob("sessions.js"):
        for n, line in enumerate(sessions.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "SameSite=Lax" in line:
                add(out, root, "LOW", "auth", "Session cookie uses SameSite=Lax", sessions, n, "Secure and HttpOnly are present, but SameSite is Lax.", "Consider SameSite=Strict if the sign-in flow remains compatible; retain same-origin checks.")
                break
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--fail-on", choices=("never", "critical", "high", "medium", "low"), default="never")
    args = parser.parse_args()
    root = args.root.resolve()
    findings = scan(root)
    if args.format == "json":
        print(json.dumps({"files": len(files(root)), "findings": [asdict(f) for f in findings]}, indent=2))
    else:
        print(f"# Vibecoder Security Review\n\nScanned {len(files(root))} tracked text files in `{root}`.\n")
        if not findings:
            print("No deterministic findings. This is not proof of security; verify deployment and dependency controls separately.")
        else:
            counts = {s: sum(f.severity == s for f in findings) for s in ("CRITICAL", "HIGH", "MEDIUM", "LOW")}
            print(", ".join(f"{n} {s.lower()}" for s, n in counts.items() if n) + ".\n\n## Findings\n")
            for i, f in enumerate(findings, 1):
                where = f"`{f.path}`" + (f":{f.line}" if f.line else "")
                print(f"### {i}. [{f.severity}] {f.title}\n\n**Category:** {f.category}  \n**Location:** {where}\n**Evidence:** `{f.evidence.replace('`', '')}`\n**Fix:** {f.fix}\n")
    if args.fail_on == "never":
        return 0
    ranks = {"low": 3, "medium": 2, "high": 1, "critical": 0}
    return int(any(ranks[f.severity.lower()] <= ranks[args.fail_on] for f in findings))


if __name__ == "__main__":
    raise SystemExit(main())

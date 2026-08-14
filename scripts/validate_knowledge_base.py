#!/usr/bin/env python3
"""Validate the Sales Academy knowledge-base structure and public safety."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parents[1]
KB_ROOT = REPO_ROOT / "knowledge-base"

REQUIRED_FILES = (
    "README.md",
    "00_FUENTE_DE_VERDAD.md",
    "01_PRODUCTO_Y_NEGOCIO.md",
    "02_VENTAS_COACHING_OPERACION.md",
    "03_MARCA_CONTENIDO_MEDIOS.md",
    "04_DECISIONES_ABIERTAS.md",
    "05_REGISTRO_DE_FUENTES.md",
    "06_GLOSARIO.md",
    "07_INVENTARIO_DASHBOARDS_REPORTES_PRESENTACIONES.md",
    "manifest.json",
    "drive-upload-manifest.json",
)

REQUIRED_TERMS = (
    "Sales Academy",
    "Smart Agent",
    "Smart GoalSheet",
    "Training Roadmap",
    "SmartBook",
    "White Label",
    "Blueprint",
    "roleplay",
    "90 minutos",
)

SECRET_PATTERNS = {
    "private key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"
    ),
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    "OpenAI-style key": re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    "generic assigned secret": re.compile(
        r"(?i)(?:api[_-]?key|secret|password|token)\s*[:=]\s*"
        r"[\"']?[A-Za-z0-9_./+=-]{16,}"
    ),
}

MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def text_files() -> list[Path]:
    allowed = {".md", ".json", ".py", ".yml", ".yaml", ".txt"}
    return [
        path
        for path in REPO_ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts and path.suffix in allowed
    ]


def validate_required_files(errors: list[str]) -> None:
    for name in REQUIRED_FILES:
        if not (KB_ROOT / name).is_file():
            fail(errors, f"Missing required file: knowledge-base/{name}")


def validate_json(errors: list[str]) -> dict:
    parsed: dict[str, object] = {}
    for path in KB_ROOT.glob("*.json"):
        try:
            parsed[path.name] = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(errors, f"Invalid JSON in {path.relative_to(REPO_ROOT)}: {exc}")
    return parsed


def validate_manifest(errors: list[str], parsed: dict) -> None:
    manifest = parsed.get("manifest.json")
    if not isinstance(manifest, dict):
        return

    documents = manifest.get("documents")
    if not isinstance(documents, list):
        fail(errors, "manifest.json: documents must be a list")
        return

    manifest_paths: set[str] = set()
    for item in documents:
        if not isinstance(item, dict) or not isinstance(item.get("path"), str):
            fail(errors, "manifest.json: each document needs a string path")
            continue
        path = item["path"]
        manifest_paths.add(path)
        if not (KB_ROOT / path).is_file():
            fail(errors, f"manifest.json references missing file: {path}")

    expected = set(REQUIRED_FILES) - {"manifest.json", "drive-upload-manifest.json"}
    missing = sorted(expected - manifest_paths)
    if missing:
        fail(errors, "manifest.json omits documents: " + ", ".join(missing))


def validate_markdown_links(errors: list[str]) -> None:
    for path in REPO_ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        content = path.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK.findall(content):
            target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_path = unquote(target.split("#", 1)[0])
            if not (path.parent / target_path).resolve().exists():
                fail(
                    errors,
                    f"Broken link in {path.relative_to(REPO_ROOT)}: {raw_target}",
                )


def validate_coverage(errors: list[str]) -> None:
    corpus = "\n".join(
        path.read_text(encoding="utf-8") for path in KB_ROOT.glob("*.md")
    )
    for term in REQUIRED_TERMS:
        if term.casefold() not in corpus.casefold():
            fail(errors, f"Required knowledge-base term not found: {term}")


def validate_secrets(errors: list[str]) -> None:
    for path in text_files():
        content = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SECRET_PATTERNS.items():
            match = pattern.search(content)
            if match:
                line = content.count("\n", 0, match.start()) + 1
                fail(
                    errors,
                    f"Possible {label} in {path.relative_to(REPO_ROOT)}:{line}",
                )


def main() -> int:
    errors: list[str] = []

    if not KB_ROOT.is_dir():
        print("ERROR: knowledge-base directory does not exist", file=sys.stderr)
        return 1

    validate_required_files(errors)
    parsed = validate_json(errors)
    validate_manifest(errors, parsed)
    validate_markdown_links(errors)
    validate_coverage(errors)
    validate_secrets(errors)

    if errors:
        print("Knowledge-base validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Knowledge-base validation passed: required files, JSON, manifest, "
        "links, coverage, and secret patterns are valid."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

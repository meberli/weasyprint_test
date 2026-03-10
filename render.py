#!/usr/bin/env python3
"""
Console app: render an HTML template with JSON data to PDF using WeasyPrint.
Usage: python render.py <template.html> <data.json> [--output output.pdf]
"""

import argparse
import json
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML, CSS


def load_json(path: Path) -> dict:
    """Load and parse JSON from file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def render_html(template_path: Path, data: dict) -> str:
    """Render Jinja2 template with data, return HTML string."""
    template_dir = template_path.parent
    template_name = template_path.name
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template(template_name)
    return template.render(**data)


def html_to_pdf(html_string: str, base_url: str | None = None) -> bytes:
    """Convert HTML string to PDF bytes."""
    html_doc = HTML(string=html_string, base_url=base_url)
    return html_doc.write_pdf()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render an HTML template with JSON data to PDF using WeasyPrint."
    )
    parser.add_argument(
        "template",
        type=Path,
        help="Path to the HTML template (Jinja2)",
    )
    parser.add_argument(
        "data",
        type=Path,
        help="Path to the JSON data file",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output PDF path (default: same as template with .pdf extension)",
    )
    args = parser.parse_args()

    if not args.template.exists():
        print(f"Error: Template not found: {args.template}", file=sys.stderr)
        return 1
    if not args.data.exists():
        print(f"Error: Data file not found: {args.data}", file=sys.stderr)
        return 1

    try:
        data = load_json(args.data)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {args.data}: {e}", file=sys.stderr)
        return 1

    try:
        html = render_html(args.template, data)
    except Exception as e:
        print(f"Error rendering template: {e}", file=sys.stderr)
        return 1

    base_url = args.template.resolve().as_uri()
    try:
        pdf_bytes = html_to_pdf(html, base_url=base_url)
    except Exception as e:
        print(f"Error generating PDF: {e}", file=sys.stderr)
        return 1

    out_path = args.output or args.template.with_suffix(".pdf")
    out_path.write_bytes(pdf_bytes)
    print(f"PDF written to: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# WeasyPrint PDF Test

Console app that renders an HTML template with JSON data to PDF using [WeasyPrint](https://weasyprint.org/). Templates use [Jinja2](https://jinja.palletsprojects.com/) for variable substitution.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

**Note:** WeasyPrint needs GTK3 on Windows (e.g. via [GTK3 Runtime](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases)). On macOS: `brew install pango gdk-pixbuf libffi`.

## Usage

```text
python render.py <template.html> <data.json> [--output output.pdf]
```

- **template** – Path to HTML file (Jinja2 syntax: `{{ variable }}`, `{% for %}`, etc.).
- **data** – Path to JSON file; keys become template variables.
- **--output, -o** – Optional PDF path. Default: same name as template with `.pdf` extension.

### Examples

```bash
# Simple report
python render.py templates/report.html data/sample.json -o report.pdf

# 3-page example with footer: page number starts at 1 on page 2 (cover has no number)
python render.py templates/three_pages.html data/three_pages.json -o three_pages.pdf
```

## Template and data

- Put your HTML in `templates/` and use `{{ key }}` for values from the JSON.
- The JSON file must be valid JSON; top-level keys are passed to the template (e.g. `title`, `items`).
- See `templates/report.html` and `data/sample.json` for a working example.

## Project layout

```text
weasyprint-test/
  render.py             # CLI entry point
  requirements.txt
  templates/
    report.html         # Sample template
    three_pages.html    # 3-page example with footer (page nr from page 2)
  data/
    sample.json         # Sample data
    three_pages.json    # Data for 3-page example
  README.md
```

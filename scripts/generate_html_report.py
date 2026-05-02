#!/usr/bin/env python3
"""
generate_html_report.py — Compile all audit artifacts into HTML report
Usage: python3 scripts/generate_html_report.py
Reads all .md files in the current directory and produces MARKETING-REPORT.html
"""

import os
import re
import json
from datetime import datetime


def read_artifact(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    return None


def parse_score_from_md(content):
    """Extract composite score from MARKETING-AUDIT.md"""
    match = re.search(r'Composite Score[:\s]+(\d+)', content or "")
    if match:
        return int(match.group(1))
    return None


def md_to_html(text):
    """Minimal markdown → HTML conversion"""
    if not text:
        return ""
    # Headers
    text = re.sub(r'^### (.+)$', r'<h3>\1</h3>', text, flags=re.MULTILINE)
    text = re.sub(r'^## (.+)$', r'<h2>\1</h2>', text, flags=re.MULTILINE)
    text = re.sub(r'^# (.+)$', r'<h1>\1</h1>', text, flags=re.MULTILINE)
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Tables (simplified)
    lines = text.split('\n')
    output_lines = []
    in_table = False
    for line in lines:
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                output_lines.append('<table>')
                in_table = True
            if re.match(r'\|[\s\-:|]+\|', line):
                continue  # Skip separator row
            cells = [c.strip() for c in line.strip('|').split('|')]
            tag = 'th' if not any(output_lines[-2:]) or '<th>' not in ''.join(output_lines[-3:]) else 'td'
            row = ''.join(f'<{tag}>{c}</{tag}>' for c in cells)
            output_lines.append(f'<tr>{row}</tr>')
        else:
            if in_table:
                output_lines.append('</table>')
                in_table = False
            if line.startswith('- ') or line.startswith('* '):
                output_lines.append(f'<li>{line[2:]}</li>')
            elif line.strip():
                output_lines.append(f'<p>{line}</p>')
            else:
                output_lines.append('')
    if in_table:
        output_lines.append('</table>')
    return '\n'.join(output_lines)


def generate_score_gauge(score):
    """Generate SVG gauge for score display"""
    if score is None:
        return '<div class="no-score">Score not available</div>'
    color = "#22c55e" if score >= 80 else "#f59e0b" if score >= 60 else "#ef4444"
    grade = "A+" if score >= 90 else "A" if score >= 85 else "B+" if score >= 80 else "B" if score >= 75 else "C+" if score >= 70 else "C" if score >= 60 else "D" if score >= 50 else "F"
    return f"""
    <div class="score-display">
        <div class="score-circle" style="border-color: {color};">
            <span class="score-number">{score}</span>
            <span class="score-label">/100</span>
        </div>
        <div class="grade-badge" style="background: {color};">Grade {grade}</div>
    </div>"""


def generate_report():
    artifacts = {
        "audit": ("MARKETING-AUDIT.md", "Full Marketing Audit"),
        "seo": ("SEO-AUDIT.md", "SEO & Discoverability"),
        "geo": ("GEO-AUDIT.md", "AI Search (GEO)"),
        "landing": ("LANDING-CRO.md", "Landing Page CRO"),
        "brand": ("BRAND-VOICE.md", "Brand Voice"),
        "personas": ("PERSONAS.md", "Audience Personas"),
        "competitors": ("COMPETITOR-ANALYSIS.md", "Competitor Analysis"),
        "funnel": ("FUNNEL-ANALYSIS.md", "Funnel Analysis"),
        "local": ("LOCAL-SEO.md", "Local SEO"),
        "retention": ("RETENTION-PLAN.md", "Retention Plan"),
        "launch": ("LAUNCH-PLAN.md", "Launch Plan"),
    }

    available = {k: (fn, title) for k, (fn, title) in artifacts.items() if os.path.exists(fn)}
    audit_content = read_artifact("MARKETING-AUDIT.md")
    composite_score = parse_score_from_md(audit_content)
    date_str = datetime.now().strftime("%B %d, %Y")

    nav_items = "".join(f'<a href="#{k}">{title}</a>' for k, (fn, title) in available.items())
    sections = ""
    for k, (fn, title) in available.items():
        content = read_artifact(fn)
        sections += f"""
        <section id="{k}" class="section">
            <h2 class="section-title">{title}</h2>
            <div class="section-content">
                {md_to_html(content)}
            </div>
        </section>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Marketing Audit Report — ProMarket v2</title>
<style>
  :root {{
    --primary: #6366f1;
    --bg: #0f172a;
    --surface: #1e293b;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --border: #334155;
    --green: #22c55e;
    --amber: #f59e0b;
    --red: #ef4444;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: system-ui, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }}
  .header {{ background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 3rem 2rem; text-align: center; border-bottom: 1px solid var(--border); }}
  .header h1 {{ font-size: 2rem; color: white; margin-bottom: 0.5rem; }}
  .header .meta {{ color: var(--muted); }}
  .layout {{ display: flex; min-height: 100vh; }}
  .sidebar {{ width: 240px; background: var(--surface); padding: 2rem 1rem; border-right: 1px solid var(--border); position: sticky; top: 0; height: 100vh; overflow-y: auto; flex-shrink: 0; }}
  .sidebar a {{ display: block; padding: 0.5rem 0.75rem; color: var(--muted); text-decoration: none; border-radius: 6px; font-size: 0.875rem; margin-bottom: 0.25rem; }}
  .sidebar a:hover {{ background: var(--border); color: var(--text); }}
  .main {{ flex: 1; padding: 2rem; max-width: 900px; }}
  .score-display {{ display: flex; flex-direction: column; align-items: center; gap: 1rem; margin: 2rem 0; }}
  .score-circle {{ width: 160px; height: 160px; border-radius: 50%; border: 8px solid; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
  .score-number {{ font-size: 3rem; font-weight: 700; line-height: 1; }}
  .score-label {{ font-size: 0.875rem; color: var(--muted); }}
  .grade-badge {{ padding: 0.5rem 1.5rem; border-radius: 9999px; font-weight: 700; font-size: 1.25rem; color: white; }}
  .section {{ margin-bottom: 3rem; border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }}
  .section-title {{ background: var(--surface); padding: 1rem 1.5rem; font-size: 1.25rem; border-bottom: 1px solid var(--border); }}
  .section-content {{ padding: 1.5rem; }}
  .section-content h1, h2, h3 {{ color: white; margin: 1rem 0 0.5rem; }}
  .section-content p {{ color: var(--text); margin-bottom: 0.75rem; }}
  .section-content li {{ margin-left: 1.5rem; margin-bottom: 0.25rem; }}
  .section-content table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.875rem; }}
  .section-content th, .section-content td {{ padding: 0.5rem 0.75rem; border: 1px solid var(--border); text-align: left; }}
  .section-content th {{ background: var(--surface); color: var(--primary); }}
  .footer {{ text-align: center; padding: 2rem; color: var(--muted); font-size: 0.875rem; border-top: 1px solid var(--border); }}
  @media print {{ .sidebar {{ display: none; }} .main {{ max-width: 100%; }} }}
</style>
</head>
<body>
<div class="header">
  <h1>📊 Marketing Audit Report</h1>
  <p class="meta">Generated by ProMarket v2 · {date_str}</p>
  {generate_score_gauge(composite_score)}
</div>
<div class="layout">
  <nav class="sidebar">
    <div style="font-size:0.75rem; color: var(--muted); margin-bottom:1rem; font-weight:600;">SECTIONS</div>
    {nav_items}
  </nav>
  <main class="main">
    {sections}
  </main>
</div>
<div class="footer">ProMarket v2 · Marketing Intelligence Platform · {date_str}</div>
</body>
</html>"""

    output_file = "MARKETING-REPORT.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ Report generated: {output_file}")
    print(f"   Sections included: {len(available)}")
    print(f"   Composite score: {composite_score or 'N/A'}")
    return output_file


if __name__ == "__main__":
    generate_report()

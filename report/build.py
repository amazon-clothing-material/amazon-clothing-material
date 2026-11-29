"""Build report/report.pdf: python report/build.py

sections/*.md (fixed order) + AI-prompts appendix from ai-prompts.md
-> quarto's bundled pandoc -> HTML -> Edge/Chrome headless print to PDF.
Needs: quarto (its bundled mermaid.js draws the one figure in Appendix B), Edge or Chrome, pymupdf + pypdf.
Page rules: letter, 1in margins, 11 pt serif, single-spaced.
"""
import os, re, shutil, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEC = ROOT / "report" / "sections"
ORDER = ["01_introduction", "related_work", "related_implementations", "04_data_analysis",
         "05_methods", "06_experimental_setup", "07_results", "08_analysis", "09_discussion",
         "10_conclusion", "11_references", "12_contributions_ai_usage", "13_appendix_setup",
         "14_appendix_details"]
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
CSS = """
@page { size: letter; margin: 1in; }
.ttl { text-align: center; margin: 0 0 8pt; } .ttl b { font-size: 14pt; }
body { font: 11pt/1.15 "Times New Roman", Times, serif; margin: 0; text-align: justify; }
h1 { font-size: 14pt; margin: 12pt 0 4pt; } h2 { font-size: 12pt; margin: 9pt 0 3pt; }
h3 { font-size: 11pt; margin: 7pt 0 2pt; }
p { margin: 0 0 6pt; } li { margin: 0; }
h1, h2, h3, figure, tr, pre { break-inside: avoid; } h1, h2, h3 { break-after: avoid; }
h1#references, h1[id^=statement], h1[id^=appendix] { break-before: page; }
table { border-collapse: collapse; margin: 4pt 0 8pt; font-size: 10pt; width: calc(100% - 1pt); }
td code { word-break: break-all; }
th, td { border: 0.5pt solid #444; padding: 1pt 4pt; text-align: left; vertical-align: top; }
img { max-width: 100%; } figure { margin: 4pt 0; text-align: center; } figcaption { text-align: left; font-size: 10pt; }
code, pre { font: 10pt Consolas, monospace; }
pre, pre code, code.sourceCode, code.sourceCode > span { white-space: pre-wrap !important; overflow-wrap: anywhere; }
"""
TITLE = ('<div class="ttl" style="text-align:center"><b>What Is It Made Of? Predicting Clothing Material, Ratings, and Material '
         'Sentiment from Amazon Listings and Reviews</b><br>Nguyen Ha, Yanglin Hu, Rui Song<br>'
         'CS6140 Machine Learning, Fall 2026, Northeastern University<br>'
         'https://github.com/johnha912/amazon-clothing-material</div>\n\n')


def main():
    parts = [(SEC / f"{n}.md").read_text(encoding="utf-8").strip() for n in ORDER]
    rows = [l for l in (ROOT / "ai-prompts.md").read_text(encoding="utf-8").splitlines() if l.startswith("|")]
    parts.append("# Appendix C: AI Prompts Used\n\nEvery prompt sent to any AI tool for this project, "
                 "in the order used (copied verbatim from `ai-prompts.md`).\n\n" + "\n".join(rows))
    md = TITLE + "\n\n".join(parts).replace("](../../", "](")  # sections live two levels below the repo root
    with tempfile.TemporaryDirectory(prefix="klm") as tmp:
        tmp = Path(tmp)
        (tmp / "report.css").write_text(CSS, encoding="utf-8")
        (tmp / "report.md").write_text(md, encoding="utf-8")
        html = tmp / "report.html"
        subprocess.run(["quarto", "pandoc", str(tmp / "report.md"), "-f", "markdown", "-t", "html5",
                        "-s", "--embed-resources", "--mathml", "--resource-path", f"{ROOT}{os.pathsep}{SEC}",  # sections use ../assets/ "-c", str(tmp / "report.css"),
                        "--metadata", "title=Report", "--metadata", "pagetitle=Report", "-V", "document-css=false",
                        "-o", str(html)], check=True, cwd=ROOT, shell=True)
        text = html.read_text(encoding="utf-8")
        # drop pandoc's title block, add mermaid for the one pipeline figure
        text = re.sub(r'<header id="title-block-header">.*?</header>', "", text, flags=re.S)
        # our CSS goes last: pandoc's embedded default (36em body, 12pt print) would otherwise win
        text = text.replace("</head>", f"<style>{CSS}body {{ max-width: none; padding: 0; hyphens: manual; }}</style></head>")
        # mermaid wants bare text: drop pandoc's code wrapper and syntax-highlight spans
        text = re.sub(r'(?:<div class="sourceCode"[^>]*>)?<pre class="(?:sourceCode )?mermaid"[^>]*><code[^>]*>(.*?)</code></pre>(?:</div>)?',
                      lambda m: '<pre class="mermaid">' + re.sub(r"<[^>]+>", "", m.group(1)).replace("&quot;", '"') + "</pre>", text, flags=re.S)
        # quarto ships mermaid.js (global __esbuild_esm_mermaid_nm), so no internet is needed
        js = Path(shutil.which("quarto")).parent.parent / "share/formats/html/mermaid/mermaid.js"
        text = text.replace("</body>", f'<script src="{js.as_uri()}"></script><script>'
                            'const m = __esbuild_esm_mermaid_nm.mermaid; const mm = m.default || m; '
                            'mm.initialize({startOnLoad:false}); mm.run({querySelector:"pre.mermaid"});</script></body>')
        html.write_text(text, encoding="utf-8")
        browser = next(b for b in BROWSERS if Path(b).exists())
        out = ROOT / "report" / "report.pdf"
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp / 'prof'}", "--virtual-time-budget=20000",
                        f"--print-to-pdf={out}", html.as_uri()], check=True, capture_output=True)
    import fitz  # pymupdf; headless Edge cannot print a custom page-number footer
    with fitz.open(out) as doc:
        for i, pg in enumerate(doc, 1):
            pg.insert_textbox(fitz.Rect(0, 750, pg.rect.width, 770), str(i), fontname="tiro", fontsize=10, align=1)
        doc.save(str(out) + ".tmp");
    os.replace(str(out) + ".tmp", out)
    from pypdf import PdfReader
    pages = [p.extract_text() for p in PdfReader(out).pages]
    ref = next(i for i, t in enumerate(pages) if re.search(r"^References\s*$", t, re.M)) + 1
    print(f"{out}: {len(pages)} pages; References starts on page {ref} -> body = {ref - 1} pages (or fewer)")
    for i, t in enumerate(pages, 1):
        for m in re.finditer(r"[^\n]*\b(TODO|pending|TBD)\b[^\n]*", t, re.I):
            print(f"  p{i}: {m.group(0).strip()[:100]}")


if __name__ == "__main__":
    main()

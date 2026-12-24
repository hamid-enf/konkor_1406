#!/usr/bin/env python3
"""Regenerate DIGITAL_LOGIC_PRIORITY_NOTEBOOK.pdf from DIGITAL_LOGIC_PRIORITY_NOTEBOOK.html.

Usage (from this folder):  python3 make_pdf.py

Uses a headless Chromium (the @sparticuz/chromium build fetched via npm,
extracted to /tmp/spz/run) driven by puppeteer-core (in /tmp/pdftools).
If those are missing, the script recreates them (needs network access to
registry.npmjs.org, which is available in the Arena sandbox).
Fonts (Vazirmatn + DejaVu Serif) are local files in ./fonts and are loaded
via @font-face, so Persian text shapes correctly in the PDF.
"""
import os, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, "DIGITAL_LOGIC_PRIORITY_NOTEBOOK.html")
PDF = os.path.join(HERE, "DIGITAL_LOGIC_PRIORITY_NOTEBOOK.pdf")
TOOLS = "/tmp/pdftools"
CHROMIUM = os.environ.get("CHROMIUM_EXE", "/tmp/spz/run/chromium")
LD = "/tmp/spz/run/libs/lib"

MJS = r"""
import puppeteer from 'puppeteer-core';
const [exe, html, out, ld] = process.argv.slice(2);
const browser = await puppeteer.launch({
  executablePath: exe, headless: true,
  env: { ...process.env, LD_LIBRARY_PATH: ld },
  args: ['--no-sandbox','--disable-setuid-sandbox','--disable-gpu',
         '--disable-dev-shm-usage','--font-render-hinting=none',
         '--disable-extensions','--mute-audio'],
});
const page = await browser.newPage();
await page.goto('file://' + html, { waitUntil: 'networkidle0', timeout: 120000 });
await new Promise(r => setTimeout(r, 800));
await page.pdf({ path: out, format: 'A4', printBackground: true,
                 preferCSSPageSize: true,
                 margin: { top: '0', bottom: '0', left: '0', right: '0' },
                 timeout: 180000 });
await browser.close();
console.log('PDF written:', out);
"""

def sh(cmd, **kw):
    print("+", " ".join(cmd)); subprocess.run(cmd, check=True, **kw)

def ensure_tools():
    os.makedirs(TOOLS, exist_ok=True)
    if not os.path.exists(os.path.join(TOOLS, "node_modules", "puppeteer-core")):
        sh(["npm", "init", "-y"], cwd=TOOLS, stdout=subprocess.DEVNULL)
        sh(["npm", "install", "puppeteer-core"], cwd=TOOLS)
    if not os.path.exists(CHROMIUM):
        # fetch @sparticuz/chromium (bundles Chromium + libs) via npm registry
        work = "/tmp/spz"; os.makedirs(work, exist_ok=True)
        sh(["npm", "pack", "@sparticuz/chromium"], cwd=work)
        import glob, tarfile, io
        tgz = sorted(glob.glob(work + "/*.tgz"))[-1]
        subprocess.run(["tar", "xzf", tgz, "-C", work], check=True)
        import brotli
        exe = brotli.decompress(open(work + "/package/bin/chromium.br", "rb").read())
        os.makedirs(os.path.dirname(CHROMIUM), exist_ok=True)
        open(CHROMIUM, "wb").write(exe); os.chmod(CHROMIUM, 0o755)
        raw = brotli.decompress(open(work + "/package/bin/al2023.tar.br", "rb").read())
        tarfile.open(fileobj=io.BytesIO(raw)).extractall(os.path.dirname(CHROMIUM) + "/libs")

def main():
    ensure_tools()
    mjs = os.path.join(TOOLS, "make_pdf.mjs")
    open(mjs, "w").write(MJS)
    sh(["node", mjs, CHROMIUM, HTML, PDF, LD])

if __name__ == "__main__":
    main()

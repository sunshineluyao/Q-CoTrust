"""Check current PDF slide order, legacy guide references, and separate films."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
talk = ROOT / 'docs/talks/satquml'
guide = (talk/'README.md').read_text(encoding='utf-8')
notes = (talk/'nine-minute-talk.md').read_text(encoding='utf-8')
pdf = talk/'Q-CoTrust-Interdisciplinary.pdf'
if not pdf.read_bytes().startswith(b'%PDF-'):
    raise ValueError('Missing PDF talk')
pages = int(re.search(r'^Pages:\s+(\d+)', subprocess.check_output(
    ['pdfinfo', str(pdf)], text=True), re.M).group(1))
numbers = [int(i) for i in re.findall(r'^## (\d+) · ', notes, re.M)]
if numbers != list(range(1, pages + 1)) or pages != 23:
    raise ValueError('PDF page count and current talk guide disagree')
if pdf.name not in guide or pdf.name not in (ROOT/'README.md').read_text():
    raise ValueError('The current PDF must be linked from both guides')
legacy = (talk/'speaker-script.md').read_text(encoding='utf-8')
old_ids = [int(i) for i in re.findall(r'<a id="slide-(\d+)"></a>', legacy)]
entries = [(int(i),int(j)) for i,j in re.findall(r'^\| (\d+) \| .*?\(speaker-script\.md#slide-(\d+)\) \|', guide, re.M)]
if entries != [(i,i) for i in old_ids] or not entries:
    raise ValueError('Legacy PDF guide and note anchors disagree')
links = re.findall(r'\(([^()]+\.mp4)\)',guide)
for link in links:
    if not (talk/link).is_file():
        raise FileNotFoundError(link)
print(f'{pages} current PDF pages, {len(entries)} legacy entries, {len(links)} linked films.')

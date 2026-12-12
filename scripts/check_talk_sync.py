"""Check the SaTQuML slide order, speaker text and embedded films against the teaching release."""
from pathlib import Path
import hashlib
import json
import posixpath
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TALK = ROOT / 'docs/talks/satquml'
NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
}
RID = '{' + NS['r'] + '}id'


def targets(package, part):
    directory, name = posixpath.split(part)
    relpath = posixpath.join(directory, '_rels', name + '.rels')
    return {entry.get('Id'): entry for entry in ET.fromstring(package.read(relpath))}


def resolve(part, rel):
    target = rel.get('Target')
    if target.startswith('/'):
        return target.lstrip('/')
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))


def read_guide():
    # The per-slide table links each speaker anchor and, on movie slides, its exact scene file.
    items = {}
    for line in (TALK / 'README.md').read_text(encoding='utf-8').splitlines():
        entry = re.match(r'^\| (\d+) \| .*?\(speaker-script\.md#slide-(\d+)\) \|', line)
        if entry:
            index, anchor = map(int, entry.groups())
            if index != anchor or index in items:
                raise ValueError(f'Guide entry {index} has a duplicate or incorrect speaker anchor')
            clip = re.search(r'\(\.\./\.\./\.\./(media/tutorials/[^)]+\.mp4)\)', line)
            items[index] = ROOT / clip.group(1) if clip else None
    return items


def main():
    guide = read_guide()
    script = (TALK / 'speaker-script.md').read_text(encoding='utf-8')
    matches = re.findall(r'<a id="slide-(\d+)"></a>.*?\*\*English\*\*  \n(.*?)\n\n', script, re.S)
    if not matches or len(matches) != len(guide):
        raise ValueError('The talk guide and speaker notes have different numbers of slides')
    speeches = {int(i): (en,) for i, en in matches}
    translations = json.loads((TALK / 'original-note-hashes.json').read_text(encoding='utf-8'))
    movies = 0
    with ZipFile(TALK / 'Q-CoTrust-SaTQuML-Slides.pptx') as package:
        pres = 'ppt/presentation.xml'
        slides = ET.fromstring(package.read(pres)).findall('p:sldIdLst/p:sldId', NS)
        if set(guide) != set(range(1, len(slides)+1)) or set(speeches) != set(guide):
            raise ValueError('The PowerPoint, talk guide and speaking notes disagree on slide numbers')
        slide_targets = targets(package, pres)
        for i, slide in enumerate(slides, 1):
            part = resolve(pres, slide_targets[slide.attrib[RID]])
            root = ET.fromstring(package.read(part))
            rels = targets(package, part)
            notes_rel = next(r for r in rels.values() if r.get('Type').endswith('/notesSlide'))
            notes = ET.fromstring(package.read(resolve(part, notes_rel)))
            paragraphs = {''.join(n.itertext()) for n in notes.findall('.//a:t', NS)}
            for version in speeches[i]:
                if version not in paragraphs:
                    raise ValueError(f'Slide {i}: speaker notes differ from the script')
            if translations[str(i)] not in {hashlib.sha256(t.encode()).hexdigest() for t in paragraphs}:
                raise ValueError(f'Slide {i}: embedded translation changed since the archived talk')
            embedded = root.findall('.//a:videoFile', NS)
            if len(embedded) != int(guide[i] is not None):
                raise ValueError(f'Slide {i}: the PowerPoint and guide disagree on the scene')
            if embedded:
                movie_part = resolve(part, rels[embedded[0].attrib['{'+NS['r']+'}link']])
                if package.read(movie_part) != guide[i].read_bytes():
                    raise ValueError(f'Slide {i}: the embedded film differs from {guide[i].name}')
                movies += 1
    print(f'{len(guide)} slides, {len(speeches)} English notes and embedded translations and {movies} identical embedded films.')


if __name__ == '__main__':
    main()

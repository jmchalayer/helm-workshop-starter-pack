"""Build only the reviewed, allowlisted participant payload. Standard library only."""
from pathlib import Path
import hashlib, json, re, zipfile

ROOT = Path(__file__).resolve().parents[1]
NAMES = ('helm-onboarding', 'daily-briefing', 'morning-planning', 'evening-reflection', 'weekly-planning', 'goal-planning', 'yearly-review')
BASE = ('AGENTS.md', 'CLAUDE.md', 'README.md', 'START-HERE.md', 'VERSION', 'LICENSE')

def build():
    files = {name: (ROOT / name).read_bytes() for name in BASE}
    # Participant folders get their own ignore list; the repository's .gitignore must keep AGENTS.md tracked.
    files['.gitignore'] = (ROOT / 'scripts' / 'participant.gitignore').read_bytes()
    for name in NAMES:
        data = (ROOT / 'skills' / name / 'SKILL.md').read_bytes()
        text = data.decode()
        assert text.startswith('---\n'), f'{name}: missing frontmatter'
        front, body = text[4:].split('\n---\n', 1)
        assert re.search(r'^name: '+re.escape(name)+r'\s*$', front, re.M), name
        assert re.search(r'^description: .+', front, re.M), name
        assert body.strip(), name
        assert not re.search(r'https?://|/Users/|jm@|jena\.so', text), f'{name}: external dependency or private detail'
        for prefix in ('skills', '.agents/skills', '.claude/skills'):
            relative = f'{prefix}/{name}/SKILL.md'
            destination = ROOT / relative
            if prefix != 'skills':
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(data)
            files[relative] = data
    manifest = {'format': 1, 'version': (ROOT/'VERSION').read_text().strip(),
                'files': {key: hashlib.sha256(value).hexdigest() for key,value in sorted(files.items())}}
    files['MANIFEST.json'] = (json.dumps(manifest, indent=2)+'\n').encode()
    (ROOT/'MANIFEST.json').write_bytes(files['MANIFEST.json'])
    dist=ROOT/'dist'; dist.mkdir(exist_ok=True)
    archive=dist/'helm-workshop-starter-pack.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in sorted(files.items()):
            info=zipfile.ZipInfo(name, (2026,12,7,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            z.writestr(info,data)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(files)
        for name,checksum in manifest['files'].items():
            assert hashlib.sha256(z.read(name)).hexdigest()==checksum
    digest=hashlib.sha256(archive.read_bytes()).hexdigest()
    (dist/'SHA256SUMS').write_text(f'{digest}  {archive.name}\n')
    print(f'Validated {len(NAMES)} skills, {len(files)} packaged files. SHA-256: {digest}')

if __name__ == '__main__':
    build()

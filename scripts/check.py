"""Verify the planning kit, skills registry, and fixture evidence without installing dependencies."""
import csv
import hashlib
from pathlib import Path
from shutil import which

root = Path(__file__).resolve().parents[1]

required_docs = [
    'AGENTS.md',
    'README.md',
    'tasks/T01.md',
    *[
        f'docs/{name}.md'
        for name in (
            'HANDOVER',
            'DATA',
            'STRATEGY',
            'WORKFLOW',
            'DECISIONS',
            'ROADMAP',
            'SKILLS',
            'ARCHITECTURE',
            'FORMULAS',
            'REQUIREMENTS',
            'UI-SPEC',
            'TESTING',
            'AGENT-ROLES',
            'CHANGELOG',
        )
    ],
]
for name in required_docs:
    assert (root / name).read_text(encoding='utf8').strip(), f'Empty or missing: {name}'

skills = [
    'ponytail',
    'rtk',
    'kite-import',
    'justnifty',
    'price-action',
    'chart-ui',
    'trade-review',
    'start-task',
    'review-task',
    'formula-validation',
    'python-backend',
    'react-frontend',
    'database-integrity',
    'testing-and-quality',
    'documentation-handover',
]
for skill in skills:
    path = root / '.agents' / 'skills' / skill / 'SKILL.md'
    text = path.read_text(encoding='utf8')
    assert text.startswith(f'---\nname: {skill}\n'), f'Invalid frontmatter name in {skill}'
    assert '\ndescription:' in text, f'Missing description in {skill}'
    if skill == 'ponytail':
        digest = hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
        assert digest == '9badd22a32e19cb884e46dfa8d3aae82bb81dfa5484105b8b4f0262df823a509', 'Ponytail SKILL.md hash mismatch'
        assert 'MIT License' in path.with_name('LICENSE').read_text(encoding='utf8'), 'Ponytail LICENSE missing'

# Verify skills registry lists every skill
skills_doc = (root / 'docs' / 'SKILLS.md').read_text(encoding='utf8')
for skill in skills:
    assert f'`{skill}`' in skills_doc, f'Skill missing from docs/SKILLS.md: {skill}'

def fixture(name):
    with (root / 'fixtures' / name).open(newline='', encoding='utf8') as stream:
        return {r['Date']: r for r in csv.DictReader(stream)}

a, b = fixture('early.csv'), fixture('later.csv')
assert len(a) == 2 and len(b) == 3 and a.keys() < b.keys()
changed = [k for k in a if a[k] != b[k]]
assert len(changed) == 1 and '10:50' in changed[0]
assert (a[changed[0]]['High'], b[changed[0]]['High']) == ('25339.90', '25366.00')

print(f'PASS | {len(required_docs)} documents, {len(skills)} skills (including 2 workflows), fixture evidence')
print('Optional RTK:', which('rtk') or 'missing, use plain Git')

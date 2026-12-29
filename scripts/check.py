"""Verify the planning kit and fixture evidence without installing dependencies."""
import csv
import hashlib
from pathlib import Path
from shutil import which

root = Path(__file__).resolve().parents[1]
for name in ['AGENTS.md','README.md','tasks/T01.md',
             *[f'docs/{n}.md' for n in 'HANDOVER DATA STRATEGY WORKFLOW DECISIONS ROADMAP SKILLS'.split()],
             '.agents/skills/start-task/SKILL.md','.agents/skills/review-task/SKILL.md']:
    assert (root/name).read_text(encoding='utf8').strip(), name
for skill in 'ponytail rtk kite-import justnifty price-action chart-ui trade-review start-task review-task'.split():
    path = root/'.agents/skills'/skill/'SKILL.md'
    assert path.read_text(encoding='utf8').startswith(f'---\nname: {skill}\n'), skill
    if skill == 'ponytail':
        assert hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest() == '9badd22a32e19cb884e46dfa8d3aae82bb81dfa5484105b8b4f0262df823a509'
        assert 'MIT License' in path.with_name('LICENSE').read_text(encoding='utf8')

def fixture(name):
    with (root/'fixtures'/name).open(newline='', encoding='utf8') as stream:
        return {r['Date']: r for r in csv.DictReader(stream)}

a, b = fixture('early.csv'), fixture('later.csv')
assert len(a) == 2 and len(b) == 3 and a.keys() < b.keys()
changed = [k for k in a if a[k] != b[k]]
assert len(changed) == 1 and '10:50' in changed[0]
assert (a[changed[0]]['High'], b[changed[0]]['High']) == ('25339.90','25366.00')
print('PASS | documents, 9 skills including 2 workflows, fixture evidence')
print('Optional RTK:', which('rtk') or 'missing, use plain Git')

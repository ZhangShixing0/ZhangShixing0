"""Run the Skill Center inventory experiment against a local source checkout."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def add_skill(folder, name, description):
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n",
        encoding="utf-8",
    )


def read_inventory(source, profile):
    # Launch a fresh interpreter so the scanner reads its paths from this fixture.
    environment = os.environ.copy()
    environment.update(
        CODEX_HOME=str(profile / ".codex"),
        SKILL_CENTER_HOME=str(profile / "inventory"),
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONIOENCODING="utf-8",
    )
    environment.pop("SKILL_PROJECT_ROOTS", None)
    subprocess.run(
        [sys.executable, "-c", INVENTORY_CHECK],
        cwd=source / "scripts",
        env=environment,
        check=True,
    )


INVENTORY_CHECK = """
from skill_store import list_skills, scan_skills

scan_skills()
all_skills = list_skills()
children = sorted(skill['name'] for skill in all_skills if skill['source_kind'] == 'plugin')
found = [skill['name'] for skill in list_skills(query='caption timing')]
absent = list_skills(query='unlisted-voice-mixer')
print(f'{len(all_skills)} inventory entries')
print('Plugin entries:', ', '.join(children))
print('Description search:', ', '.join(found))
print(f'Missing name: {len(absent)} results')
assert len(all_skills) == 12
assert children == ['cue-check', 'draft-layout']
assert found == ['cue-check']
assert not absent
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Path to the skill-center repository")
    source = parser.parse_args().checkout.resolve()
    if not (source / "scripts" / "skill_store.py").is_file():
        parser.error("Point checkout at the root of the skill-center repository.")
    with tempfile.TemporaryDirectory(prefix="inventory-case-") as folder:
        profile = Path(folder)
        personal = profile / ".codex" / "skills"
        for index in range(10):
            name = f"sample-{index:02d}"
            add_skill(personal / name, name, f"Local sample number {index}.")
        plugin = profile / ".codex" / "plugins" / "cache" / "demo-source" / "editor" / "1.0" / "skills"
        add_skill(plugin / "cue-check", "cue-check", "Check caption timing for a video.")
        add_skill(plugin / "draft-layout", "draft-layout", "Lay out a draft article.")
        read_inventory(source, profile)


if __name__ == "__main__":
    main()

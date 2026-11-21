"""Link a TStack checkout into the global skill directories for all three agents."""

import os
from pathlib import Path
import stat
import subprocess
import sys


REPO = Path(__file__).resolve().parents[1]
SOURCES = (REPO / "skills", REPO / "custom-skills")


def link_target(path):
    try:
        target = os.readlink(path)
    except OSError:
        return None

    # Windows returns extended-length paths for directory junctions.
    if target.startswith("\\\\?\\UNC\\"):
        target = "\\\\" + target[8:]
    elif target.startswith("\\\\?\\"):
        target = target[4:]
    return (path.parent / target).resolve()


def install_link(path, source):
    if os.name == "nt":
        # Junctions do not require administrator rights or Developer Mode.
        subprocess.run(
            [
                "powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                "$ErrorActionPreference = 'Stop'; "
                "New-Item -ItemType Junction -Path $env:TSTACK_LINK_PATH "
                "-Target $env:TSTACK_LINK_TARGET | Out-Null",
            ],
            env=dict(os.environ, TSTACK_LINK_PATH=str(path), TSTACK_LINK_TARGET=str(source)),
            check=True,
        )
    else:
        path.symlink_to(source, target_is_directory=True)


def main():
    home = Path.home()
    claude_home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser()
    destinations = {
        "Antigravity": home / ".gemini" / "config" / "skills",
        "Claude Code": claude_home / "skills",
        "Codex": home / ".agents" / "skills",
    }

    skills = {}
    for directory in SOURCES:
        for skill in sorted(directory.iterdir()):
            if (skill / "SKILL.md").is_file():
                name = skill.name.casefold()
                if name in skills:
                    raise ValueError(f"Duplicate skill name: {skills[name]} and {skill}")
                skills[name] = skill

    for directory in destinations.values():
        for skill in skills.values():
            path = directory / skill.name
            if os.path.lexists(path) and link_target(path) != skill:
                raise ValueError(f"Existing skill at {path}. Move it aside and retry.")

    for agent, directory in destinations.items():
        directory.mkdir(parents=True, exist_ok=True)
        for skill in skills.values():
            path = directory / skill.name
            if not os.path.lexists(path):
                install_link(path, skill)
            if not (path / "SKILL.md").is_file():
                raise ValueError(f"Cannot read the installed skill at {path}")

        for path in directory.iterdir():
            target = link_target(path)
            if target is None or target.parent not in SOURCES or target.name != path.name:
                continue
            if target == skills.get(path.name.casefold()):
                continue
            if getattr(path.lstat(), "st_reparse_tag", None) == stat.IO_REPARSE_TAG_MOUNT_POINT:
                path.rmdir()
            else:
                path.unlink()

        print(f"{agent}: {len(skills)} skills at {directory}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        sys.exit(str(error))

#!/usr/bin/env python3
"""Install copywriting-formal-indo as an Agent Skill (SKILL.md) for any supported coding agent.

    python install.py                      # ~/.agents/skills + every agent detected on this machine
    python install.py --agent claude codex # specific agents only
    python install.py --project .          # project-level install into ./.agents/skills and ./.claude/skills
    python install.py --link               # symlink instead of copy (edits/learned rules stay in this repo)
    python install.py --uninstall
    python install.py --list               # show supported agents and target folders

Skill folders verified against each vendor's docs as of 2026-10.
"""

import argparse
import shutil
import sys
from pathlib import Path

NAMA = "copywriting-formal-indo"
REPO = Path(__file__).resolve().parent
HOME = Path.home()
# Only what the skill needs at runtime; docs/examples/tests stay in the repo.
ISI = ["SKILL.md", "jenis", "references", "templates", "data", "scripts", "requirements.txt"]

# agent -> (user-level skills dir, folder whose existence means "agent installed")
AGENTS = {
    "universal": (HOME / ".agents/skills", None),  # Codex, Cursor, Copilot, OpenCode, Windsurf/Devin,
    #                                                Cline, Roo, Goose, Amp, Qwen Code, Kimi, Gemini CLI
    "claude": (HOME / ".claude/skills", HOME / ".claude"),
    "antigravity-cli": (HOME / ".gemini/antigravity-cli/skills", HOME / ".gemini/antigravity-cli"),
    "antigravity": (HOME / ".gemini/config/skills", HOME / ".gemini"),
    "kiro": (HOME / ".kiro/skills", HOME / ".kiro"),
    "zcode": (HOME / ".zcode/skills", HOME / ".zcode"),
}
# Agents that read ~/.agents/skills, so `--agent codex` etc. map to "universal".
ALIAS = {a: "universal" for a in ("codex", "cursor", "copilot", "opencode", "windsurf", "devin", "cline",
                                   "roo", "goose", "amp", "qwen", "kimi", "gemini-cli")}
PROYEK = [".agents/skills", ".claude/skills"]


def pasang(tujuan: Path, link: bool):
    target = tujuan / NAMA
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif target.exists():
        shutil.rmtree(target)
    tujuan.mkdir(parents=True, exist_ok=True)
    if link:
        target.symlink_to(REPO, target_is_directory=True)
    else:
        target.mkdir()
        for nama in ISI:
            src = REPO / nama
            if src.is_dir():
                shutil.copytree(src, target / nama, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            elif src.exists():
                shutil.copy2(src, target / nama)
    return target


def hapus(tujuan: Path):
    target = tujuan / NAMA
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif target.exists():
        shutil.rmtree(target)
    else:
        return None
    return target


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--agent", nargs="+", metavar="NAME",
                    help="agents to install for (default: universal + detected). See --list")
    ap.add_argument("--project", metavar="DIR", help="install into a project instead of the user profile")
    ap.add_argument("--link", action="store_true", help="symlink to this repo instead of copying")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--list", action="store_true", help="list supported agents and folders")
    a = ap.parse_args()

    if a.list:
        for nama, (folder, _) in AGENTS.items():
            print(f"{nama:<16} {folder}")
        print(f"{'(aliases)':<16} {', '.join(sorted(ALIAS))} -> universal")
        return

    if a.project:
        tujuan = [Path(a.project).resolve() / p for p in PROYEK]
    elif a.agent:
        salah = [x for x in a.agent if x not in AGENTS and x not in ALIAS]
        if salah:
            sys.exit(f"unknown agent: {', '.join(salah)} (see --list)")
        kunci = dict.fromkeys(ALIAS.get(x, x) for x in a.agent)
        tujuan = [AGENTS[k][0] for k in kunci]
    else:
        tujuan = [AGENTS["universal"][0]] + [f for n, (f, tanda) in AGENTS.items()
                                            if n != "universal" and tanda and tanda.exists()]

    for t in tujuan:
        if a.uninstall:
            hasil = hapus(t)
            print(f"removed  {hasil}" if hasil else f"absent   {t / NAMA}")
        else:
            print(f"{'linked ' if a.link else 'copied '}  {pasang(t, a.link)}")

    if not a.uninstall:
        try:
            import docx  # noqa: F401
        except ImportError:
            print("\nNext: python -m pip install python-docx   (needed to build .docx)")
        print("Restart your agent (or reload skills), then ask it to write a formal Indonesian document.")


if __name__ == "__main__":
    main()

"""Load the installed local skill instructions needed for one project stage."""

import argparse
import os
from pathlib import Path


STAGES = {
    "start": ("in-your-own-words", "reframe"),
    "decide": ("grilling",),
    "spec": ("sharpen",),
    "design": ("architect",),
    "compare": ("arena",),
    "build": ("poteto-mode",),
    "review": ("blast-radius", "interrogate", "arena"),
    "verify": (),
    "repair": ("poteto-mode",),
}


def load_skill(name):
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    for root in (codex_home, Path.home() / ".agents"):
        path = root / "skills" / name / "SKILL.md"
        if path.is_file():
            return path, path.read_text(encoding="utf-8-sig")
    raise FileNotFoundError(f"找不到 {name}/SKILL.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--tdd", action="store_true")
    parser.add_argument("--refactor", action="store_true")
    args = parser.parse_args()
    if args.refactor and args.stage != "build":
        parser.error("--refactor 仅适用于 build")
    names = STAGES[args.stage]
    if args.tdd:
        if args.stage not in ("build", "repair"):
            parser.error("--tdd 仅适用于 build 或 repair")
        names = ("tdd", *names)

    if args.stage == "verify":
        print("运行实际入口并对照验收条件。失败回 repair，未验证项注明原因。")
    missing = []
    for name in names:
        try:
            path, body = load_skill(name)
        except (OSError, UnicodeError) as error:
            missing.append(f"{name} 加载失败，{error}")
            continue
        print(f"\n## {name} ({path})\n{body}")
        if name == "poteto-mode":
            playbook = "refactoring" if args.refactor else "feature"
            if args.stage == "repair":
                playbook = "bug-fix"
            guide = path.parent / "playbooks" / f"{playbook}.md"
            try:
                print(f"\n## {guide}\n{guide.read_text(encoding='utf-8-sig')}")
            except (OSError, UnicodeError) as error:
                missing.append(f"{playbook} 加载失败，{error}")
    if missing:
        parser.exit(1, "\n".join(missing) + "\n")


if __name__ == "__main__":
    main()

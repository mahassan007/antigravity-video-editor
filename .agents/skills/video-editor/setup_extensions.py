"""Install optional renderers and their official agent guidance in this workspace."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

SKILL = Path(__file__).resolve().parent
WORKSPACE = SKILL.parents[2]


def run(arguments, cwd=None):
    subprocess.run([str(value) for value in arguments], cwd=cwd, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python-deps", action="store_true")
    parser.add_argument("--remotion-skills", action="store_true")
    parser.add_argument("--remotion-runtime", action="store_true")
    args = parser.parse_args()
    if args.python_deps:
        run([sys.executable, "-m", "pip", "install", "-r", SKILL / "extensions/requirements.txt"])
    if args.remotion_skills:
        git = shutil.which("git")
        if not git:
            parser.error("Git is required to install the official Remotion skills.")
        manifest = json.loads((SKILL / "extensions/sources.json").read_text())
        entry = manifest["remotion-skills"]
        checkout = WORKSPACE / ".integrations/remotion-skills"
        if not checkout.exists():
            run([git, "clone", "https://github.com/remotion-dev/skills.git", checkout])
        changes = subprocess.check_output([git, "-C", str(checkout), "status", "--porcelain"], text=True)
        if changes.strip():
            parser.error(f"Local changes in {checkout}. Preserve them before updating.")
        run([git, "-C", checkout, "fetch", "origin", entry["commit"]])
        run([git, "-C", checkout, "checkout", "--detach", entry["commit"]])
        source = checkout / "skills/remotion-best-practices"
        destination = WORKSPACE / ".agents/skills/remotion-best-practices"
        if destination.exists():
            if destination.is_symlink() and destination.resolve() == source.resolve():
                print("Official Remotion skills already registered.")
            else:
                parser.error(f"{destination} already exists. Keep it and review its version manually.")
        else:
            try:
                destination.symlink_to(source, target_is_directory=True)
            except OSError:
                shutil.copytree(source, destination)
        print(f"Official Remotion skills registered at {destination}")
    if args.remotion_runtime:
        npm = shutil.which("npm.cmd") or shutil.which("npm")
        if not npm:
            parser.error("Install a compatible Node.js LTS runtime with npm first.")
        project = SKILL / "extensions/remotion"
        font_dir = project / "public/fonts"
        font_dir.mkdir(parents=True, exist_ok=True)
        for folder, output in [("inter", "Inter.ttf"), ("notonastaliqurdu", "NotoNastaliqUrdu.ttf")]:
            source = next((SKILL / "assets/fonts" / folder).glob("*.ttf"))
            shutil.copy2(source, font_dir / output)
        run([npm, "install"], cwd=project)
        run([npm, "exec", "--", "remotion", "browser", "ensure"], cwd=project)
    print("Requested setup steps completed. Run the sample render before declaring rendering ready.")


if __name__ == "__main__":
    main()

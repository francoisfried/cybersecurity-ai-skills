"""Validate the approved catalog and its reproducible single-skill downloads."""
import argparse
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
CATALOG = {
    "vulnerability-management": [
        "coverage-review", "remediation-verification", "vulnerability-triage",
    ],
    "governance-risk-compliance": ["exception-review"],
    "security-measurement": ["metrics-brief"],
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_skill(path, build):
    name = path.parent.name
    content = path.read_text(encoding="utf-8")
    # The collection uses a restricted, plain-scalar YAML header.
    metadata = re.fullmatch(
        r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n(.+)",
        content, re.DOTALL,
    )
    require(metadata, f"{path}: expected name, description and instructions")
    slug, description, body = metadata.groups()
    require(slug == name and len(name) <= 64, f"{path}: invalid name")
    require(0 < len(description) <= 1024 and description[0].isalpha()
            and description.strip() == description and ": " not in description
            and " #" not in description and not description.endswith(":")
            and description.lower() not in {"true", "false", "yes", "no", "on", "off", "null"},
            f"{path}: use a plain text description explaining when to use the skill")
    require(body.strip().startswith("# "), f"{path}: missing instruction heading")
    example = path.with_name("example.md").read_text(encoding="utf-8")
    require(re.fullmatch(r"# Synthetic practice case\n\s*## Input\n\s*\S.*?\n## Expected output\n\s*\S.*",
                         example, re.DOTALL), f"{name}: missing practice input or output")
    package = ROOT / "packages" / (name + ".zip")
    member = name + "/SKILL.md"
    data = path.read_bytes()
    if build:
        package.parent.mkdir(exist_ok=True)
        with ZipFile(package, "w") as archive:
            archive.writestr(ZipInfo(member), data)
    with ZipFile(package) as archive:
        require(archive.namelist() == [member] and archive.read(member) == data,
                f"{package}: rebuild using python3 check.py --build")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="refresh skill ZIP files")
    args = parser.parse_args()
    paths = {ROOT / "skills" / discipline / name / "SKILL.md"
             for discipline, names in CATALOG.items() for name in names}
    require(set(ROOT.rglob("SKILL.md")) == paths, "Skill files differ from approved catalog")
    for path in sorted(paths):
        check_skill(path, args.build)
    require({p.stem for p in (ROOT / "packages").glob("*.zip")} ==
            {p.parent.name for p in paths}, "Package set differs from catalog")
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            local = target.split("#")[0]
            if local and "://" not in local:
                require((path.parent / local).is_file(), f"{path}: broken link {target}")
    print(f"Validated {len(paths)} skills, their examples, downloads and local file links.")


if __name__ == "__main__":
    main()

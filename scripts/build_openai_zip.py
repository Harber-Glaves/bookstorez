"""Build dist/bookstorez-openai.zip, the package uploaded at platform.openai.com/plugins."""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "plugins/bookstorez"  # the Claude plugin, which holds the skills both packages use
FILES = {name: ROOT / name for name in ("plugin.json", "mcp.json", "README.md", "LICENSE", "assets/logo.png")}
FILES |= {p.relative_to(CLAUDE).as_posix(): p for p in sorted(CLAUDE.glob("skills/*/SKILL.md"))}

plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
claude = json.loads((CLAUDE / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
assert plugin["version"] == claude["version"] == server["version"], "the three version numbers must match"

openai = plugin["extensions"]["com.openai"]
listing, cases = openai["interface"], openai["review"]["test_cases"]
for field, limit in {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}.items():
    assert 0 < len(listing[field]) <= limit, f"{field} is {len(listing[field])} characters, the limit is {limit}"
assert len(listing["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in listing["defaultPrompt"])
assert len(cases["positive"]) == 5 and len(cases["negative"]) == 3
assert len(server["description"]) <= 100, "the registry allows 100 characters"

out = ROOT / "dist" / "bookstorez-openai.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for name, path in FILES.items():
        z.write(path, name)
print(f"{out} ({len(FILES)} files, version {plugin['version']})")

import os
import json
import urllib.request
from datetime import datetime, timezone

USERNAME = os.getenv("GITHUB_REPOSITORY_OWNER", "abhinavbuilds2005")
TOKEN = os.getenv("GITHUB_TOKEN", "")

headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-telemetry"}
if TOKEN:
    headers["Authorization"] = f"Bearer {TOKEN}"

def fetch_json(url):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))

user = fetch_json(f"https://api.github.com/users/{USERNAME}")
repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")

public_repos = user.get("public_repos", 0)
followers = user.get("followers", 0)
total_stars = sum(r.get("stargazers_count", 0) for r in repos)
updated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 120" width="100%">
  <style>
    .mono {{ font-family: 'Fira Code', ui-monospace, SFMono-Regular, monospace; }}
    .lbl {{ font-size: 11px; fill: #64748B; letter-spacing: 1px; }}
    .num {{ font-size: 28px; font-weight: 800; fill: #F8FAFC; }}
    .accent {{ fill: #00E5FF; }}
    .green {{ fill: #10B981; }}
  </style>
  <rect width="960" height="120" rx="12" fill="#0A0F1A" stroke="#1E293B" stroke-width="1.5" />
  <text x="48" y="44" class="mono lbl">PUBLIC REPOS</text>
  <text x="48" y="84" class="mono num accent">{public_repos}</text>

  <line x1="250" y1="24" x2="250" y2="96" stroke="#1E293B" stroke-width="1.2" />
  <text x="290" y="44" class="mono lbl">TOTAL STARS</text>
  <text x="290" y="84" class="mono num green">{total_stars}</text>

  <line x1="500" y1="24" x2="500" y2="96" stroke="#1E293B" stroke-width="1.2" />
  <text x="540" y="44" class="mono lbl">FOLLOWERS</text>
  <text x="540" y="84" class="mono num">{followers}</text>

  <line x1="720" y1="24" x2="720" y2="96" stroke="#1E293B" stroke-width="1.2" />
  <text x="760" y="44" class="mono lbl">LAST SYNC (UTC)</text>
  <text x="760" y="80" class="mono" font-size="14" font-weight="600" fill="#94A3B8">{updated_at}</text>
</svg>
'''

os.makedirs("assets", exist_ok=True)
with open("assets/live-stats.svg", "w", encoding="utf-8") as f:
    f.write(svg)

"""Render public repository totals and star rankings from paginated gh api output."""
import json
import sys
from html import escape

repos = [r for page in json.load(sys.stdin) for r in page if not r["fork"]]
repos.sort(key=lambda r: (-r["stargazers_count"], r["name"]))
stars = sum(r["stargazers_count"] for r in repos)
forks = sum(r["forks_count"] for r in repos)
top = repos[:5]
peak = max(1, top[0]["stargazers_count"])
colors = ["#ffcc59", "#ff65b4", "#54cdff", "#54ebc4", "#b697ff"]

print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="370" viewBox="0 0 880 370"
     font-family="Consolas, 'Liberation Mono', monospace" font-size="24" fill="#edf4ff">
  <title>Hsuant's public projects, excluding forks</title>
  <defs>
    <pattern id="gaps" width="20" height="20" patternUnits="userSpaceOnUse">
      <path fill="#060d21" d="M16 0h4v20h-4z"/>
    </pattern>
  </defs>
  <path fill="#060d21" d="M0 0h880v370H0z"/>
  <path fill="#102344" d="M0 0h880v96H0z"/>
  <g shape-rendering="crispEdges">
    <g transform="translate(36 24) scale(4)">
      <path fill="#54cdff" d="M1 0h9v9H2v1h8v2H1v-1H0V1h1z"/>
      <path fill="#102344" d="M2 1h7v7H2zM4 9h3v4H4z"/>
      <path fill="#54cdff" d="M3 3h1v1H3zm0 2h1v1H3zm1 4h3v3H6v-1H5v1H4z"/>
    </g>
    <g transform="translate(333 24) scale(4)">
      <path fill="#ffcc59" d="M5 0h2v2h1v2h4v2h-1v1h-1v1H9v2h1v2H8v-1H7v-1H5v1H4v1H2v-2h1V8H2V7H1V6H0V4h4V2h1z"/>
      <path fill="#fff3b0" d="M2 5h3V4h1v2H2z"/>
    </g>
    <path fill="#ff65b4" transform="translate(632 24) scale(4)" fill-rule="evenodd"
      d="M0 0h4v4H3v1h6V4H8V0h4v4h-1v3H7v1h1v4H4V8h1V7H1V4H0zM1 1v2h2V1zm8 0v2h2V1zM5 9v2h2V9z"/>
  </g>
  <g font-weight="bold" font-size="30">
    <text x="96" y="58">{len(repos)} repos</text>
    <text x="400" y="58">{stars} stars</text>
    <text x="696" y="58">{forks} forks</text>
  </g>
  <g fill="#a4badd" font-size="21">
    <text x="32" y="135">Most starred projects</text>
    <text x="848" y="135" text-anchor="end">Stars</text>
  </g>''')

for i, repo in enumerate(top):
    name = repo["name"]
    label = name if len(name) <= 15 else name[:14] + "…"
    count = repo["stargazers_count"]
    width = round(496 * count / peak)
    print(f'''  <g transform="translate(0 {155 + 42 * i})">
    <title>{escape(name)} · {count} stars</title>
    <text x="32" y="20">{escape(label)}</text>
    <path fill="#1a3052" d="M260 0h496v22H260z"/>
    <rect x="260" width="{width}" height="22" fill="{colors[i]}"/>
    <path fill="url(#gaps)" d="M260 0h496v22H260z"/>
    <text x="848" y="20" text-anchor="end" font-weight="bold" fill="{colors[i]}">{count}</text>
  </g>''')
print("</svg>")

#!/usr/bin/env python3
"""Daily color-grouped artwork rotation for DOINKPATH's GitHub profile README."""

import datetime
import os
import sys

GROUPS = [
    {
        "id": "wgr-jrpg-jdm-muaythai",
        "palette": "White, Gold & Red",
        "title": "JRPG · JDM · Muay Thai",
        "banner": "art/wgr-jrpg-jdm-muaythai-banner.png",
        "banner_alt": "JRPG twilight touge JDM coupe and Muay Thai gear key art",
        "feature": "art/wgr-jrpg-jdm-muaythai-feature.png",
        "feature_alt": "16-bit JRPG pixel-art street garage and outdoor Muay Thai ring",
        "emblem": "art/wgr-jrpg-jdm-muaythai-emblem.png",
        "emblem_alt": "Ink-and-gold-leaf Muay Thai, JDM, and JRPG crest",
    },
    {
        "id": "wgr-editorial",
        "palette": "White, Gold & Red",
        "title": "Motorsport Print, Zine & Crest",
        "banner": "art/wgr-editorial-banner.png",
        "banner_alt": "Japanese risograph motorsport editorial banner",
        "feature": "art/wgr-editorial-feature.png",
        "feature_alt": "Streetwear screen-print zine collage",
        "emblem": "art/wgr-editorial-emblem.png",
        "emblem_alt": "Art Deco motorsport car-club crest",
    },
    {
        "id": "wgr-showroom",
        "palette": "White, Gold & Red",
        "title": "Showroom & Racetrack Infrastructure",
        "banner": "art/wgr-showroom-banner.png",
        "banner_alt": "White-forward showroom tech garage banner",
        "feature": "art/wgr-showroom-feature.png",
        "feature_alt": "Crimson and gold racetrack infrastructure artwork",
        "emblem": "art/wgr-showroom-emblem.png",
        "emblem_alt": "Gold and red pixel-art hexagonal emblem",
    },
    {
        "id": "purple-cyan-playful",
        "palette": "Orchid Purple & Cyan",
        "title": "Playful Garage & Pipelines",
        "banner": "art/purple-cyan-playful-banner.png",
        "banner_alt": "Orchid purple and cyan playful tech garage banner",
        "feature": "art/purple-cyan-playful-feature.png",
        "feature_alt": "Neon racetrack infrastructure artwork",
        "emblem": "art/purple-cyan-playful-emblem.png",
        "emblem_alt": "Purple and cyan pixel-art hexagonal badge",
    },
    {
        "id": "purple-cyan-tech",
        "palette": "Orchid Purple & Cyan",
        "title": "Core Infrastructure Stack",
        "banner": "art/purple-cyan-tech-banner.png",
        "banner_alt": "Orchid purple and cyan GitHub profile banner",
        "feature": "art/purple-cyan-tech-feature.png",
        "feature_alt": "Isometric infrastructure systems artwork",
        "emblem": "art/purple-cyan-tech-emblem.png",
        "emblem_alt": "Hexagonal terminal and nodes emblem",
    },
]

EPOCH = datetime.date(2026, 12, 20)


def pick_group(override_index=None):
    if override_index is not None:
        return GROUPS[override_index % len(GROUPS)]
    now_est = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
    day_offset = (now_est.date() - EPOCH).days
    return GROUPS[day_offset % len(GROUPS)]


def render_readme(group):
    return f"""<p align="center">
  <img src="{group["banner"]}" alt="{group["banner_alt"]}" width="100%" />
</p>

<h2 align="center">Doink LazPath · <code>DOINKPATH</code></h2>
<p align="center">
  <strong>JUST CHILLIN!!</strong> · Infrastructure · Tooling · JRPG · JDM · Muay Thai
</p>

<p align="center">
  <sub>Today's color theme: <strong>{group["palette"]}</strong> — {group["title"]} (rotates daily)</sub>
</p>

<table>
  <tr>
    <td width="64%" align="center">
      <img src="{group["feature"]}" alt="{group["feature_alt"]}" width="100%" />
    </td>
    <td width="36%" align="center">
      <img src="{group["emblem"]}" alt="{group["emblem_alt"]}" width="100%" />
    </td>
  </tr>
</table>
"""


def main():
    override = None
    env_idx = os.environ.get("GROUP_INDEX", "").strip()
    if len(sys.argv) > 1:
        override = int(sys.argv[1])
    elif env_idx:
        override = int(env_idx)

    group = pick_group(override)
    readme = render_readme(group)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)
    print(f"Selected group: {group['id']} ({group['palette']} — {group['title']})")


if __name__ == "__main__":
    main()

"""Turn on each episode's notebook and video links once its video is public.

Reads tools/release.json and updates, for every episode:
  * the episode table in the top-level README.md (between the episodes markers),
  * the "Video:" line in episodes/<folder>/README.md,
  * the "**Video:**" line in the notebook's first cell.

An episode counts as released when its publish_at time has passed and, with
--check-youtube, YouTube also reports the video as public (oEmbed answers 200).
Until then the table shows the release date instead of the links.

The script only rewrites files whose text changes, so it is safe to run as
often as you like. Usage:

    python tools/publish_links.py                  # date only
    python tools/publish_links.py --check-youtube  # date and YouTube status
    python tools/publish_links.py --now 2026-12-21T16:05:00Z   # preview a day
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "frankarv/hugging-face-in-2027"
START = "<!-- episodes:start -->"
END = "<!-- episodes:end -->"
PHOENIX = timezone(timedelta(hours=-7))  # Arizona: MST all year, no DST


def parse_time(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def youtube_is_public(video_id: str) -> bool | None:
    """True if public, False if private or missing, None if YouTube can't be reached."""
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(
        f"https://www.youtube.com/watch?v={video_id}", safe=""
    )
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return resp.status == 200
    except urllib.error.HTTPError as err:
        if err.code in (401, 403, 404):
            return False
        return None
    except (urllib.error.URLError, TimeoutError):
        return None


def release_date(ep: dict) -> str:
    when = parse_time(ep["publish_at"]).astimezone(PHOENIX)
    return f"{when:%a} {when.day} {when:%b %Y}"


def video_url(ep: dict) -> str:
    return f"https://youtu.be/{ep['youtube']}"


def table(episodes: list[dict], released: dict[str, bool]) -> str:
    rows = [
        "| # | Episode | Notebook | Video |",
        "|---|---|---|---|",
    ]
    for ep in episodes:
        nb_path = f"episodes/{ep['folder']}/{ep['notebook']}"
        if released[ep["id"]]:
            colab = f"https://colab.research.google.com/github/{REPO}/blob/main/{nb_path}"
            notebook = f"[notebook]({nb_path}) · [Colab]({colab})"
            video = f"[▶ watch]({video_url(ep)})"
        else:
            notebook = "with the video"
            video = f"out {release_date(ep)}"
        rows.append(f"| {ep['id']} | {ep['title']} | {notebook} | {video} |")
    return "\n".join(rows)


def update_readme(path: Path, episodes: list[dict], released: dict[str, bool]) -> bool:
    text = path.read_text(encoding="utf-8")
    block = f"{START}\n{table(episodes, released)}\n{END}"
    if START in text:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    else:
        # First run: replace the hand-written table under "## Episodes".
        new, n = re.subn(
            r"(## Episodes\n\n)\|.*?\n(?!\|)", lambda m: m.group(1) + block + "\n", text, count=1, flags=re.S
        )
        if n != 1:
            sys.exit(f"Could not find the episode table in {path}")
    return write_if_changed(path, text, new)


def video_line(ep: dict, is_released: bool) -> str:
    if is_released:
        return f"[Watch on YouTube]({video_url(ep)})"
    return f"coming {release_date(ep)}"


def update_episode_readme(path: Path, ep: dict, is_released: bool) -> bool:
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    line = f"Video: {video_line(ep, is_released)}"
    if re.search(r"^Video: .*$", text, flags=re.M):
        new = re.sub(r"^Video: .*$", lambda _: line, text, count=1, flags=re.M)
    else:
        new = re.sub(r"^(Notebook: .*)$", lambda m: f"{m.group(1)}\n\n{line}", text, count=1, flags=re.M)
    return write_if_changed(path, text, new)


def update_notebook(path: Path, ep: dict, is_released: bool) -> bool:
    # Edit the raw JSON text so the notebook's formatting is left untouched.
    text = path.read_text(encoding="utf-8")
    new, n = re.subn(
        r'(\*\*Video:\*\* )[^"\\]*', lambda m: m.group(1) + video_line(ep, is_released), text, count=1
    )
    if n != 1:
        print(f"warning: no **Video:** line in {path}", file=sys.stderr)
        return False
    json.loads(new)  # still valid JSON
    return write_if_changed(path, text, new)


def write_if_changed(path: Path, old: str, new: str) -> bool:
    if new == old:
        return False
    path.write_text(new, encoding="utf-8")
    print(f"updated {path.relative_to(ROOT)}")
    return True


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check-youtube", action="store_true", help="also require the video to be public")
    ap.add_argument("--now", help="pretend it is this UTC time (ISO 8601), for previews")
    args = ap.parse_args()

    now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    episodes = json.loads((ROOT / "tools" / "release.json").read_text(encoding="utf-8"))["episodes"]

    released: dict[str, bool] = {}
    for ep in episodes:
        due = now >= parse_time(ep["publish_at"])
        if due and args.check_youtube:
            public = youtube_is_public(ep["youtube"])
            if public is None:
                print(f"{ep['id']}: YouTube unreachable, going by the date", file=sys.stderr)
            elif not public:
                print(f"{ep['id']}: due but the video is not public yet, keeping it hidden", file=sys.stderr)
                due = False
        released[ep["id"]] = due
        print(f"{ep['id']}: {'released' if due else 'upcoming'}")

    update_readme(ROOT / "README.md", episodes, released)
    for ep in episodes:
        folder = ROOT / "episodes" / ep["folder"]
        update_episode_readme(folder / "README.md", ep, released[ep["id"]])
        update_notebook(folder / ep["notebook"], ep, released[ep["id"]])


if __name__ == "__main__":
    main()

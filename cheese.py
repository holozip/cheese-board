"""Show the achievements visible on your GitHub profile."""

import json
import re
import subprocess
import sys
from html.parser import HTMLParser

from milestones import public_counts, report


def github(path, *args):
    return subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", path, *args], encoding="utf-8"
    )


class BadgeReader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.badges = []
        self.on_board = False

    def handle_starttag(self, tag, attrs):
        if tag == "details" and dict(attrs).get("data-achievement-slug"):
            self.badges.append(dict(attrs)["data-achievement-slug"])

    def handle_data(self, data):
        if data.strip() == "Earned achievements":
            self.on_board = True


def visible_badges(page):
    reader = BadgeReader()
    reader.feed(page)
    reader.close()
    if not reader.on_board and not reader.badges:
        raise ValueError("GitHub did not return a public achievements list.")
    return reader.badges


def main():
    login = json.loads(github("user"))["login"]
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", login):
        raise ValueError("Unexpected GitHub username.")
    url = f"https://github.com/{login}?tab=achievements"
    badges = visible_badges(github(url))
    print(f"🧀  @{login}  ·  {url}")
    print("Visible badges  " + (", ".join(badges) or "none"))
    print(report(*public_counts(github, login)))


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        sys.exit("Install the GitHub CLI (gh) and run gh auth login.")
    except subprocess.CalledProcessError:
        sys.exit("GitHub request failed. Check gh auth status and profile visibility.")
    except (ValueError, KeyError) as exc:
        sys.exit(str(exc))

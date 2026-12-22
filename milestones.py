"""Public activity estimates. Only the profile can confirm an award."""

import json


QUERY = """
query($search: String!) {
  viewer {
    repositories(first: 1, ownerAffiliations: [OWNER], privacy: PUBLIC,
                 isFork: false, orderBy: {field: STARGAZERS, direction: DESC}) {
      nodes { name stargazerCount }
    }
  }
  search(query: $search, type: ISSUE, first: 1) { issueCount }
}
"""


def public_counts(github, login):
    result = json.loads(github(
        "graphql", "-f", f"query={QUERY}", "-f",
        f"search=is:pr is:merged is:public author:{login}",
    ))["data"]
    repos = result["viewer"]["repositories"]["nodes"]
    stars = repos[0]["stargazerCount"] if repos else 0
    return result["search"]["issueCount"], stars


def progress(count, targets):
    for goal in targets:
        if count < goal:
            return f"{count} / {goal}  ({goal - count} to go)"
    return f"{count}  (highest estimate reached)"


def report(merges, stars):
    return "\n".join([
        "Public activity · next estimated milestones",
        f"  Pull Shark   {progress(merges, (2, 16, 128, 1024))} merged PRs",
        f"  Starstruck   {progress(stars, (16, 128, 512, 4096))} stars on one repo",
    ])

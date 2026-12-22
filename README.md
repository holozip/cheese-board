# 🧀 Cheese Board

A tiny experiment in GitHub achievements. Which badges actually show up on your profile, and how close are you to the next tier?

[GitHub awards achievements automatically](https://docs.github.com/en/account-and-profile/reference/profile-reference#earning-achievements). The milestones in this project are [community estimates](https://github.com/Schweinepriester/github-profile-achievements), so activity counts and visible badges can disagree.

## Check your profile

With Python 3.9+ and the [GitHub CLI](https://cli.github.com/) signed in to GitHub.com, run the following in this checkout.

```sh
python3 cheese.py
```

The command uses `gh api` to identify your account and read the public achievement cards from your profile. Hidden badges stay hidden. If GitHub changes its HTML, the list may become unavailable. No API key goes in the code.

Run `python3 -m unittest` for the offline tests.

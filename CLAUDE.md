# Sunday-Protocol-Games/.github: working rules

This repository is special to GitHub. Everything in it is public, and parts of it act on every repository in the organization:

- `profile/README.md` is the public page at https://github.com/Sunday-Protocol-Games.
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md` and `.github/ISSUE_TEMPLATE/` are the defaults for every
  repository that has no file of its own. A change here changes all of them at once.
- `scripts/scan-org.py` compares the organization's repositories with the profile page.

The members-only page is a separate private repository, `.github-private`. Update the two together.

## Ground rules

- Don't commit, push, or change repository or organization settings unless asked. Pushing here publishes immediately.
- Sign off every commit with `git commit -s`, using GitHub's no-reply address. A commit message describes the change only.
- This file is public too: nothing private goes in it.
- Say what you verified and how. "Links work" means you checked them.

## Adding a repository to the page

1. Run `python3 scripts/scan-org.py`. It needs the GitHub CLI, signed in, and changes nothing.
2. Add a row for each repository it says is missing, under its game line, in the table and in the boxes above it:

   ```
   | Project | What it is | Read it to learn |
   |---|---|---|
   | [hate-example](https://github.com/Sunday-Protocol-Games/hate-example) | One plain phrase, from the repository's own README | What its code teaches |
   ```

   A game's box goes in `profile/covers/`, 400 pixels wide, made from its `art/cover.jpg`, with a description in its `alt`.
   When a box changes, make it again.

3. Do what it says a repository lacks. Changing settings needs a yes first.
4. Run it again until it exits 0, then update `.github-private`.

## Publishing a repository

- Name it for its line: `hate-<name>` for *Humans & Tax Evasion*.
- Publish a clean copy with a new first commit, never the private repository's history.
- Before it is made public, look for credentials, account numbers, email addresses, private hosts and private notes.
- **Code only:** `LICENSE`, the Apache 2.0 text byte for byte (download it, never retype it), a `NOTICE` with the copyright line, and a
  two-line SPDX header in each source file.
- **Code with any of a game's writing, characters, pictures or music in it:** the same, but the Apache text is `LICENSE-APACHE-2.0.txt`
  and `LICENSE.md` says, by path, what it covers and what is not licensed. No bare `LICENSE`: GitHub would label the whole repository
  Apache 2.0, which is wrong. Never call such a repository "open source" as a whole; its code is.
- Fonts and other third-party material keep their own licenses and notices.
- The line's age marking goes in the README, with its footnote directly under it. For *Humans & Tax Evasion*: "For mature audiences,
  18 and up.\*" and "\*There is nothing in here that would harm a 13-year-old. They just have not suffered enough to enjoy it."

## What stays fixed

- The logos in `profile/assets/` come from the brand kit. Replace them with newer files from it; never redraw or edit them.
- `profile/pictures/game-night.jpg` is a painting from the core sourcebook (`art/chapters/d-evening.png` there, AI-made), cropped.
- `CODE_OF_CONDUCT.md` is the Contributor Covenant 3.0, verbatim except for how to report and the enforcement note, removed to
  accept the recommended process. Don't edit the rest.
- ™, never ®. "Sunday Protocol Games" is always written in full.
- No counts in prose: they go stale.
- Never add `FUNDING.yml` without being asked.
- Issue forms set no labels: GitHub needs a template's label to exist in every repository that uses it.

## Writing

Plain and specific, in American English. A joke may sit beside a fact and never in place of one: the security, conduct and licensing
instructions must be clear to somebody who doesn't know the games.

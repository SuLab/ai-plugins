# Adding or updating a plugin

The catalog lists plugins that live in their own repositories. Each entry
pins a plugin to an exact, reviewed commit, so changes reach Scripps users
only when the catalog is updated.

## Requirements for a plugin

- A valid Claude Code plugin: `claude plugin validate <path>` passes.
- A `version` in `.claude-plugin/plugin.json`, bumped for every release.
  Claude Code only updates installed copies when the version changes.
- No `<` or `>` in any skill's `description` (zip uploads reject them).
- A license (`LICENSE` file or `license` in plugin.json).
- A README that says what the plugin does, what accounts or costs it
  involves, and who supports it.
- Reviewed for what it does on users' machines: commands it runs,
  services it sends data to, and secrets it handles. Secrets must never be
  requested in chat.

## Adding a plugin

Open a pull request that adds an entry to `.claude-plugin/marketplace.json`:

```json
{
  "name": "my-plugin",
  "source": { "source": "github", "repo": "owner/my-plugin", "sha": "<full commit sha>" },
  "description": "One sentence, no angle brackets.",
  "version": "1.0.0",
  "homepage": "https://github.com/owner/my-plugin",
  "license": "MIT"
}
```

and a row in the README's plugin table. `name` and `version` must match the
plugin's own plugin.json at that commit.

## Releasing an update

1. In the plugin's repo: bump `version`, merge, and note the new commit sha.
   (Optionally tag it: `claude plugin tag . --push`.)
2. Here: open a pull request changing that entry's `sha` and `version`.
3. Once it merges, users get it with `claude plugin update`, or
   automatically if they turned on auto-update.

## Checks

Every pull request runs `scripts/check_catalog.py`, which fetches each
plugin at its pinned commit and checks the rules above. Run it locally with
`python3 scripts/check_catalog.py` (needs git and the `claude` CLI).
Private plugin repos can't be checked from GitHub Actions without a token;
list public repos, or add one.

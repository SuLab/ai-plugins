# Su and Wu lab AI plugins for Claude Code

A catalog (a Claude Code "marketplace") of plugins built by and for the Su
and Wu labs at Scripps Research. Add it once, then install any plugin listed
below.

## Install

In Claude Code, type:

```
/plugin marketplace add SuLab/ai-plugins
```

Then install the plugins you want, for example:

```
/plugin install peapod@ai-plugins
```

Restart Claude Code (or type `/reload-plugins`). Each plugin's own page says
how to get started.

On Windows, if your Claude Code sessions run in WSL: adding a plugin from the
Claude desktop app's Plugins page installs it on the Windows side, where WSL
sessions don't see it. Run `claude plugin marketplace add SuLab/ai-plugins`
and `claude plugin install <plugin>@ai-plugins` in a WSL terminal instead,
then start a new session.

## Plugins

| Plugin | What it does | Start with |
|---|---|---|
| [PEApod](https://github.com/andrewsu/peapod) | Podcast Episodes by AI: a personalized research podcast, written from new papers and news for your interests and published to a private feed on your own accounts. | say "set up PEApod" |

## Updates

Plugins here are pinned to reviewed releases. To get the latest reviewed
versions, run in a terminal:

```
claude plugin marketplace update ai-plugins
claude plugin update <plugin>@ai-plugins
```

then restart Claude Code. Or turn on auto-update: type `/plugin`, open the
ai-plugins marketplace and switch it on.

## Using these tools at Scripps

These plugins run on your own computer under your own accounts. Follow
Scripps Research's policy on AI use (Policy 708, in the
[administrative guide](https://scrippsresearch.sharepoint.com/sites/adminguide)),
including what data you send to outside services. For access, seats or
organization-managed features in Claude, contact the Scripps IT Help Desk
(helpdesk@scripps.edu).

## Adding a plugin

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

The catalog is MIT-licensed; see [LICENSE](LICENSE). Each plugin has its own
license.

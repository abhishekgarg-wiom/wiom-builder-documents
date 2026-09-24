# serve/ — repo files for AI agents, over a secret URL

A zero-dependency Node server, deployed on Railway, that serves the files allow-listed in `publish.txt` as raw Markdown. The main users are AI agents (Claude Code, claude.ai), not people.

## The link

```
https://<railway-domain>/<ACCESS_TOKEN>/llms.txt
```

**The link is the key.** Anyone who has it can read every published file. Share it the way you would share a password, one person at a time, and never post it in a public channel. Search engines are told not to index it (`robots.txt`, plus `X-Robots-Tag: noindex` on every response); that stops indexing, but it does not stop a leaked link from working.

| Route | Returns |
|---|---|
| `/<token>/llms.txt` (or `/<token>/`) | An index of every published file: full URL, first heading, size |
| `/<token>/all.md` | Every published file concatenated, one `<!-- file: path -->` marker per file |
| `/<token>/<repo path>` | One file, raw |
| `/robots.txt`, `/healthz` | Public; used by crawlers and Railway |

Anything else, including a wrong token, returns `404`.

## Choosing what is published

`publish.txt` is the only control. A file it doesn't match is never served.

```
context/            publish a whole folder
some/file.md        publish one file
!_archive/          exclude that name wherever it appears (excludes always win)
!some/folder/       exclude that path from the repo root
```

1. Edit `publish.txt`.
2. Run `node serve/server.js --list` to see exactly which files will be published.
3. Open a PR and paste the `--list` output into it, so the reviewer can see the change.
4. Merge to `main`. Railway redeploys, and the change is live in about a minute.

A new file added inside an already-published folder goes live on the next deploy without any change to `publish.txt`. `_archive/` must stay excluded, because archived files are superseded drafts.

## Deployment

Railway project `wiom-context` → service `context-server`, in the `wiom-agents` workspace. These are set on the service itself, not in a config file: Dockerfile path `serve/Dockerfile`, healthcheck `/healthz`, and the `ACCESS_TOKEN` variable.

**Automatic deploys** need the service connected to `wiom-tech/wiom-builder-documents` on `main`. That in turn needs Railway's GitHub app to have access to the `wiom-tech` org. Until it's connected, deploy by hand from an up-to-date `main`:

```bash
railway link --project wiom-context --service context-server --environment production
railway up --ci
```

## Rotating the token

In Railway, set a new `ACCESS_TOKEN` on the service (`openssl rand -hex 24`), which triggers a redeploy, and send the new link to everyone who needs it. The old link stops working as soon as the redeploy finishes.

## Snippet for agents

Paste this into your own `CLAUDE.md` (with the real link):

```markdown
## Wiom context
Before reasoning about Wiom, read the grounding set at <LINK>/llms.txt.
Fetch it and the files it lists with `curl -s`, not WebFetch; WebFetch summarises and loses exact wording.
Start with context/context-index.md. `<LINK>/all.md` returns the whole set in one response.
```

In claude.ai, paste the `llms.txt` link into the chat and ask Claude to read it.

## Running locally

```bash
ACCESS_TOKEN=$(openssl rand -hex 16) PORT=8080 node serve/server.js
```

The server refuses to start without an `ACCESS_TOKEN` of 16 or more characters. It needs Node 18+ and no `npm install`.

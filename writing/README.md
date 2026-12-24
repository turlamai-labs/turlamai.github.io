# Articles publishing

**English** · [简体中文](README.zh-CN.md)

## Publish from Obsidian

In [Obsidian Postly](https://github.com/turlamai-labs/obsidian-postly), set owner to `turlamai`, repository to `turlamai.github.io`, branch to `articles-content`, and target directory to `blog`. Use an existing token with Contents read/write limited to this repository. The branch contains public Markdown and staged images. Publish and withdraw from Obsidian, then verify the article at [jrtx.site/blog/](https://jrtx.site/blog/) after deployment.

## Preview and deploy

Install the Racket packages according to the [Postly setup guide](https://github.com/turlamai-labs/postly#install-and-run). Put the trusted `writing/postly.rkt` into a local copy of the content branch, then run:

```sh
bash scripts/build-articles.sh /path/to/content /tmp/jrtx-articles-preview
bash scripts/assemble-portal.sh /tmp/jrtx-articles-preview /tmp/jrtx-portal-preview
python3 -m http.server 8000 --directory /tmp/jrtx-portal-preview
```

Both output paths must be new. The assembled portal uses the current Git commit and publishes /blog/ with /blog/archive/ and /blog/feed.xml. Old /articles/ pages use static redirects and the old feed stays available.

The workflow builds the complete portal on pull requests, on `master` pushes, after content changes, on a twice-hourly fallback schedule and on manual dispatch. The `portal-preview` artifact includes the complete portal, and the run summary records the exact content commit. With Pages set to GitHub Actions and `POSTLY_PAGES_DEPLOY=true`, production runs deploy that assembled portal. GitHub can delay queued or scheduled runs.

The `articles-content` branch carries a copy of `.github/workflows/articles-content-updated.yml`. GitHub runs it when a push changes `blog/`, `assets/` or that workflow file. The job runs without repository permissions and passes no files to the deployment. The production workflow runs from `master` and checks out the latest public content separately. When updating the notification workflow, keep its two copies in sync.

A fresh deployment removes a withdrawn article from the homepage, its permalink, RSS and sitemap. Shared attachments, Git history and caches can still retain copies.

## Rollback

Clear `POSTLY_PAGES_DEPLOY` to stop future automatic deployments. This leaves the last deployment live. To restore the static portal without the generated Articles, switch Pages back to `master` and `/` with the same custom domain `jrtx.site`, then verify the homepage, product routes and assets.

# GoalMetrics — goalmetrics.net

A free, fast, lightweight football website: live results centre, match pages, league tables, World Cup and international football history, players and legends, facts, quizzes, and an About page for the founder, Muhammad Nouman. No login, no ads, no tracking, no paid services.

## How it is built

| Layer | Choice | Cost |
| --- | --- | --- |
| Site | [Astro 5](https://astro.build) static site, vanilla JS islands, one custom CSS file | Free |
| Hosting | GitHub Pages (static files served from a CDN) | Free |
| Build + data refresh | GitHub Actions, every day at 05:30 UTC and on every push | Free (within GitHub free minutes) |
| League fixtures and results | [OpenFootball](https://github.com/openfootball/football.json) (public domain) | Free |
| Current-season results | Wikipedia season pages results grids (CC BY-SA 4.0), merged by `scripts/fetch_wiki_results.py` | Free |
| International results | [martj42/international_results](https://github.com/martj42/international_results) (CC0) | Free |
| History, players, facts, quizzes, line-ups | Curated JSON in `data/curated/` | Free |

The only recurring cost is the domain name itself (goalmetrics.net, about US$12 per year at Cloudflare Registrar, paid by the founder).

## Deploy in 10 minutes (one time)

1. Create a GitHub account, then create a new **public** repository named `goalmetrics`.
2. Upload this folder (or push it with Git):
   ```bash
   git init && git add . && git commit -m "GoalMetrics launch"
   git branch -M main
   git remote add origin https://github.com/<your-account>/goalmetrics.git
   git push -u origin main
   ```
3. In the repository go to **Settings → Pages** and set **Source** to **GitHub Actions**.
4. Wait for the **Build and deploy GoalMetrics** workflow (Actions tab) to finish. The site is then live at `https://<your-account>.github.io/goalmetrics/`.
5. Buy **goalmetrics.net** (for example at Cloudflare Registrar or Namecheap).
6. Add the DNS records at your domain provider:
   - `A  @  185.199.108.153`
   - `A  @  185.199.109.153`
   - `A  @  185.199.110.153`
   - `A  @  185.199.111.153`
   - `CNAME  www  <your-account>.github.io`
7. Back in **Settings → Pages → Custom domain**, enter `goalmetrics.net` and save (the `public/CNAME` file already contains it), then tick **Enforce HTTPS**.

## Daily updates

The workflow `.github/workflows/deploy.yml` runs `npm run data` (fetch OpenFootball + merge Wikipedia results) and `npm run build`, then publishes to GitHub Pages. To refresh manually: **Actions → Build and deploy GoalMetrics → Run workflow**.

## Local development

```bash
npm install
npm run data     # refresh free data (needs Python 3 + beautifulsoup4)
npm run dev      # http://localhost:4321
npm run build    # static output in dist/
```

## Editing content (no coding)

All editorial content is in `data/curated/*.json` (facts, on-this-day, quizzes, articles, players, clubs, tournaments, line-ups). Edit the file on GitHub with the pencil icon and commit — the site rebuilds automatically. The in-site guide is at `/admin` (not indexed by search engines).

## Structure

```
scripts/            data pipeline (OpenFootball, Wikipedia merge, curation scripts)
data/generated/     machine data (regenerated daily, do not edit)
data/curated/       editorial JSON content
public/images/founder/  founder photographs (AI-enhanced, published with family permission)
src/pages/          one file per route
src/components/     header, footer, match rows, standings, quiz, founder section
src/styles/global.css  Matchday Night design with light mode
```

## Credits and licence

Site code © Muhammad Nouman. Data: OpenFootball (public domain), Kaggle international results (CC0), Wikipedia (CC BY-SA 4.0, attribution in the footer and on `/legal/data-sources`). Club badges on this site are illustrative initials, not official crests. Not affiliated with FIFA, UEFA, any league or club.

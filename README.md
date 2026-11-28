# גור אריה – driving school website (instructor: עודד אשרי)

A Hebrew (RTL), mobile-first promotional site for a driving instructor, built with Claude.
It's hosted for now on GitHub Pages. Details come from the school's Dapei Zahav listing: services, areas, address, hours and links.
Photos live in `images/` (car, roof sign, logo). Contact email: oded410@gmail.com.

## Files

- `index.html` – the whole site: road-scene hero, steps to a licence, lessons and prices,
  theory corner with official links, news feed, about, WhatsApp contact form
- `news.json` – the news feed data. Items marked `"pinned": true` have hand-written summaries.
- `scripts/update_news.py` – pulls the latest Hebrew headlines (licences, theory, traffic rules,
  fines, tests) from Google News RSS and rewrites `news.json`. Standard library only.
- `.github/workflows/news.yml` – runs the script every morning and commits `news.json` if it changed.
  You can also run it by hand: Actions → Update news feed → Run workflow.

## To customise

- WhatsApp number: `PHONE` in `index.html` (international format, no `+`).
- Name and texts: the HTML. Courses: the `lessons` list in `index.html`.
- News topics: `QUERIES` in `scripts/update_news.py`.

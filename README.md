# Mayur Brass website (mayurbrass.com)

Static site, hosted free on GitHub Pages. No frameworks or build tools needed to run it.

## Publish
1. In your GitHub repo (nikhilyamo.github.io), delete the old files and upload everything from this folder (including the hidden `.nojekyll` file and `CNAME`).
2. Commit. GitHub Pages republishes within a minute or two.
3. Old links such as `MayurBrass Hinges.html` still work: they redirect to the new pages.

## Edit content
- All text, products, finishes and model numbers are in `_build/data.py`.
- After editing run `python3 _build/build.py` (Python 3 only) to regenerate every page, `sitemap.xml`, `robots.txt` and `llms.txt`.
- Phone, email, address, Google Analytics ID: `SITE` block at the top of `_build/data.py`.

## Add a product
Add a catalogue image to `assets/img/catalogue/` (WebP, about 1400px wide, under 250 KB) and a thumbnail to `assets/img/thumbs/`, then add one entry in `PRODUCTS` in `data.py` and rebuild.

## After going live
- Add the site in Google Search Console and Bing Webmaster Tools, and submit `https://mayurbrass.com/sitemap.xml`.
- Claim and complete your Google Business Profile (same name, address and phone as the site).
- Keep the same business details on IndiaMART, TradeIndia, ExportersIndia and Facebook, and link to mayurbrass.com.

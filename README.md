# Mayur Brass — static catalogue rebuild

## Publish using GitHub Desktop (Windows)

1. Keep a backup or make a new branch in GitHub Desktop (`Current Branch` → `New Branch`, e.g. `website-catalogue-refresh`).
2. Open the existing Mayur Brass local repository via `Repository` → `Show in Explorer`.
3. Extract the downloaded website ZIP into a separate temporary folder. Copy **the contents** of the extracted folder into the repository root (where `index.html` already lives). Approve replacement of existing files. Preserve the repository's hidden `.git` folder and any deployment workflows or custom configuration not present in the supplied ZIP. Ensure `CNAME` and `.nojekyll` are included.
4. GitHub Desktop will list the changes. Review, commit with `Rebuild Mayur Brass catalogue and content`, then push the branch. Preview/review before merging into the branch configured for GitHub Pages. If deploying directly to that branch, commit and push only after review.
5. Verify the Pages publishing source remains configured for the correct branch and root folder, and the domain remains `mayurbrass.com`. Check the homepage, dropdown, a product range, contact form, sitemap and several old links on the published site.

No build step, npm installation, backend or subscription is required. The ZIP contains generated HTML and all local image assets. Use a local HTTP server at the repository root (e.g. `py -m http.server 8000` if Python is available), then open `http://localhost:8000/`. Double-clicking HTML files is not suitable because root-relative URLs require a web server.

## Maintenance
- `_build/data.py`: existing category/product structure, addresses, contact and original catalogue mappings.
- `_build/editorial.py`: reviewed category and product descriptions.
- `_build/product_views.json`: crop filenames, catalogue references and selected model labels.
- `_build/crop_catalogue.py`: optional crop regeneration using Pillow; source images retained in `assets/img/catalogue/`.
- `_build/build.py`: rebuild static pages with `py _build/build.py` from the repository root. This uses the standard Python library; regenerating crops separately requires Pillow (`py -m pip install Pillow`).
- `assets/css/style.css`, `assets/js/main.js`: responsive interface and catalogue interactions.

## Release review
- 62 indexable pages (12 categories, 44 product ranges, 4 existing core pages, 2 capability pages); 404 page; 46 legacy redirect files.
- 69 original catalogue sheets retained; 513 cropped product/design views. 178 image views have selected visually cross-checked model labels; remaining views carry catalogue image references rather than invented model numbers. Some source scans have tightly spaced products, small print, or grouped sets; cropping is not a replacement for original manufacturer photography. Inspect all model labels, cropped edges and specifications against originals before commercial use. Existing range-level model indexes are inherited and may contain imperfect scanned references. Product schema is limited to selected labelled views; no invented prices, ratings, availability or certifications.
- Over five decades of industry experience (owner-provided) is stated in the About page. The approved craftsmanship tagline is displayed below the homepage carousel and on the About page; product slides contain only product headings and navigation. Individual product cards retain an Enquire button, with WhatsApp available at page level. Confirm exact company address/postal code (204101 retained from uploaded repository), contact addresses, WhatsApp number, GA ID and any capabilities prior to release.
- No direct calling links. Enquiry form prepares a WhatsApp message or email in the customer's chosen app. It does not submit to a backend or send automatically. Actual sending and live third-party integration were not tested.
- Original rebuild browser checks (before the tagline and CTA revision): all primary HTML titles unique, 1 H1 per primary page, local referenced assets/links exist, JSON-LD parses, sitemap contains 62 URLs, no tel links. Chromium rendering/interaction checks using embedded local source assets at 1440, 820, 390 pixels: carousel next control, menu toggle/Escape, eight representative page layouts with no horizontal overflow, verified model search, image dialog and catalogue-wide search. Native HTTP navigation blocked by environment policy; browser previews used inline local assets and a simulated local search fetch. Live hosting, real external contacts, live Analytics, Search Console, SEO rankings, and all individual crop boundaries were not independently tested.
- Google Search Central SEO guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide — crawlable useful HTML content and conventional SEO are foundational; crawler allowance or llms.txt does not guarantee indexing, ranking, AI citation or inclusion.

## Tagline and CTA revision validation
Static checks: 62 indexable pages, 513 individual cards with Enquire only, 7,837 local references checked, 12 carousel slides and 44 mega-menu subcategories retained; JSON-LD and sitemap parsed successfully. Inline Chromium layout checks at 1440, 820 and 390 px on the homepage and hinges catalogue found no horizontal overflow. Direct HTTP browser navigation blocked by test environment; live functionality and external message delivery not re-tested.

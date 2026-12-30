# Hudson Valley Drywall website: handoff for the Claude Code project

Written 2026-12-19 at the end of a test session in Claude chat. Treat everything below as a starting point to confirm with the owner, not as final decisions.

## The goal

Rebuild https://www.hvdrywall.com so the owner and other staff can easily add or change photos and text, and more than one person can edit. It must be free. Keep the content of the old site, modernize the design, and add what a non-union construction company in the Hudson Valley needs to win bids.

## Decisions made

- **Hosting:** GitHub Pages (free for public repositories). Keep private files out of the repo. Limits to remember: site size 1 GB, soft bandwidth limit 100 GB a month, and Pages is not meant for sites mainly built to take payments (this site is a brochure, so fine).
- **Ownership:** create a free GitHub organization for the company with two owners and two-factor login, so the site does not belong to one person's account.
- **Editing:** Pages CMS (https://app.pagescms.org, free, open source) edits the JSON data files and uploads images in the repo. `.pages.yml` is already written. Plan on each editor having a free GitHub account. How its free-tier collaboration works (invite by email vs GitHub collaborator) was not tested, so verify it.
- **Contact form:** a free form service, Web3Forms (free tier about 250 submissions a month, per their site). The key goes in `data/site.json` as `formAccessKey`. Not connected yet.
- **Domain:** apex A records to GitHub's four IPs plus a `www` CNAME to `<org>.github.io`. Add the custom domain in repo settings first, then change DNS. Do this only after the owner approves the new site. Registrar is unknown.
- **Old URLs:** `650Road.html`, `Jerico.html`, `Tower-Holdings-Group.html`, `interior-work.html`, `current-work.html`, `portfolio-overview.html`, `portfolio-item.html` redirect to the new Projects page.

## Brand (added after the first session)

- Logo: `Images/logo.png` (160 x 97 px, transparent background) and `Images/logo-mark.png` (the mountain emblem cropped from it). The logo is small and will look soft if shown large. Ask the owner for the original vector or a high-resolution file (AI, SVG, EPS or a large PNG).
- Brand colors sampled from the logo: forest green `#103818` and gold `#d0a860`. The test build now uses green and gold, with the blueprint hero in green with gold dimension lines.
- Instagram: https://www.instagram.com/hudsonvalleydrywallny/ (handle `hudsonvalleydrywallny`). It could not be read in the chat session because Instagram blocks automated readers. Use the Instagram connector in Claude Code, or have the owner download their Instagram data export, rather than scraping. Linked from the footer.

## Owner's design feedback (important)

- Liked: the animated blueprint in the hero (a steel stud wall drawn line by line, then a drywall board slides in). Keep it, use motion sparingly.
- Did not like: the first version's overall look (it was blue and gray, before the logo colors were known), and too much information. Specifically the one-sentence description under each service.
- Wants: simple and to the point. Headline "Residential and commercial", then just a list of services. Modern dropdown menus and pill-style selectors.
- Said the current build is a test and will be reworked in a formal project. The look is still open. Ask what they dislike (fonts, colors, gray background, layout) or offer two or three distinct directions before polishing.

## What exists now (the test build)

Plain HTML, CSS and JS with no framework. A Python script generates the pages.

- Pages: `index.html`, `services.html`, `Projects.html`, `about.html`, `contact.html`, `404.html`, plus redirect stubs, `sitemap.xml`, `robots.txt`, `.nojekyll`.
- Data: `data/projects.json` (six projects), `data/site.json` (phone, email, city, service area, form key, markets).
- `css/site.css` (design tokens at the top, light and dark themes), `js/site.js` (menus, project filters, photo pop-up, form).
- `tools/build.py` regenerates the HTML pages (run `python3 tools/build.py`). Nav, services list, team and page copy live there. Consider replacing it with a small static site generator such as Eleventy or Astro, or editing the HTML directly.
- `.pages.yml` for Pages CMS. `README.md` has the owner-facing setup, editing and DNS steps.
- Photos are missing (the logo is in). Each photo spot shows a striped placeholder naming the exact file it expects. `Images/README.txt` lists the names.
- Tested in headless Chrome at desktop and 390px width: dropdowns, mobile menu, filters, deep links, pop-up, no sideways scroll, no script errors. Not tested: real photos, the form with a live key, the live GitHub Pages deploy, or Google Fonts (the test session blocked them).

## Content from the old site

- Company: Hudson Valley Drywall. Family owned, commercial and residential, fully insured. Over 50 years of combined experience. Serves the tri-state area.
- Services: metal framing, drywall, acoustical ceilings, doors and hardware, small millwork packages.
- Phone (845) 202-7745. Email hudsonvalleydrywall1@gmail.com (from the Blue Book listing, confirm it is still current).
- Team: Vinny Kelly (President), Joseph Kelly (Vice President), Joe Kelly (Project Executive), Lisa Kelly (Office Manager).
- Old site projects: Onyx (650 From Road), 110 Grill, Jericho Plaza Lobby, Tower Holdings Group (Montgomery), Apple Bank, Alo Yoga. Old image files include `Onyx 1.JPG`, `110 Grill inside.jpeg`, `Downstairs Lobby 2.jpeg`, `Mont. outside.jpg`, `apple bank ceiling.JPG`, `aloeyoga.jpeg`, `Company.jpeg`, `HV Land.jpg`, `Vinny.jpg`, `Joey.jpeg`, `Joe Kelly.JPG`, `Lisa.jpg`.
- Blue Book listing (thebluebook.com, iProView 1488135) shows Wappingers Falls, NY 12590, 40+ commercial project types, regions served, and CSI codes (05 40 00, 05 41 00, 05 42 13, 05 42 23, 01 35 16, 09 54 43, 09 54 46).

## Problems found on the old site

Contact form never worked (still the Start Bootstrap placeholder), template leftovers ("Copyright © Your Website 2021", "Modern Business - Start Bootstrap Template" title), dead project links, typos ("accoustical", "fasion", "Interioir"), no email or address, and "tri state area" is vague.

## Open questions for the owner

1. Address: Fishkill (old About page) or Wappingers Falls (Blue Book)? The name, address and phone should match everywhere.
2. Is hudsonvalleydrywall1@gmail.com the right public email? Do they want a domain email like info@hvdrywall.com?
3. Who holds the domain, and who has the login?
4. Which projects can be shown with client names (Apple Bank, Alo Yoga) and which should be anonymous? Get permission before using client names or logos.
5. Project facts to fill in: location, general contractor, year, size, scope, one or two sentences.
6. Do they want to say "non-union" or "open shop" on the site, or just show direct-employed crews and pricing? Can they do prevailing-wage work?
7. Safety numbers (EMR, OSHA logs) are shown on top builder sites. Only publish them if current and accurate.
8. Which licenses and insurance certificates apply in the counties they work in?
9. Hiring: do they want a "Join our crew" page?
10. Counties to name: Dutchess, Orange, Putnam, Ulster, Westchester, Rockland, others?

## Recommended additions (from research of top construction sites)

Working bid form with project type, location, timeline and plan upload or an email-plans option. Tap-to-call. Sector and scope filters on projects (done), plus delivery method if relevant. Project pages with scope, GC, size, year and before/after photos. A short subcontractor and GC section: insurance certificate on request, safety record, and a capabilities PDF. Named service counties for local search. A Google Business Profile with matching name, address and phone. Reviews and references (real ones only). A Join our crew page. Compressed photos. Real page titles and descriptions, schema markup (started in `index.html` and `contact.html`).

## Plan for the Claude Code project

**Set up**
1. Install Claude Code on the owner's computer. Open it in a new folder, unzip this site into it, and start the session by reading this file, `README.md` and `.pages.yml`.
2. Connect GitHub. Have the owner create the organization and an empty public repository, then let Claude Code initialize git, commit and push. Confirm Pages is enabled and the `github.io` address loads.

**Content and photos**
3. Gather assets from the owner's hard drive and the old site. With desktop control Claude can open the old site and the folders, and copy originals into `Images`. Compress them to about 2000 px on the long side.
4. Instagram connector: read recent project posts for photos and captions to fill project pages. Ask the owner which posts are fair to use, and keep client names off unless approved. Do not post or message anything without a clear go-ahead.
5. Rebuild the old site's content page by page from the live site and from the old files, so nothing is lost. Fix the typos.
6. Fill in `projects.json` with the owner's answers to the open questions.

**Design**
7. Confirm the direction with the owner first (keep the blueprint hero, simple, modern). Try two or three options in the browser, then pick one.
8. Keep: blueprint animation, pill filters, dropdown nav, light and dark themes, phone call and bid bar.
9. Check every page at phone and desktop width by looking at real screenshots, with real photos in place.

**Go live**
10. Create a Web3Forms key with the company email and add it to `data/site.json`. Send a real test.
11. Set up Pages CMS, invite the second editor, and test a real edit from a phone.
12. Prepare DNS records with the owner's registrar login, switch only after approval, then turn on Enforce HTTPS and verify old URLs redirect.
13. After launch: Google Business Profile, Search Console, Blue Book link, a quick speed check.

**Ground rules for the session**
- Ask before anything that reaches other people or can't be undone: DNS changes, publishing, sending messages, posting, deleting files.
- Do not use client logos or names without the owner's OK.
- Report anything that could not be checked instead of assuming it worked.

## Facts to double check (not verified in this session)

- Pages CMS free-tier collaboration details and editor login flow.
- Web3Forms current free limit and terms.
- That the Blue Book contact details are current.
- That GitHub Pages terms are fine for this business site (a brochure site should be, but read the current terms).

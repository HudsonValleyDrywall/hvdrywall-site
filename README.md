# Hudson Valley Drywall website

A plain HTML, CSS and JavaScript site. No build step. Hosted free on GitHub Pages.

## Your photos (do this first when you are home)

Open the `Images` folder. `Images/README.txt` lists the exact file names the site expects.
Copy those files from your hard drive into `Images` and they show up in their spots.
Until then, each spot shows a striped box with the file name it is waiting for.

Resize photos to about 2000 pixels on the long side first. GitHub Pages sites can be up to 1 GB, so keep photos small.

## Put it online (one time, about 15 minutes)

1. Make a free GitHub account for the company (use a company email). Turn on two-factor login.
2. Create a free GitHub **organization** (for example `hvdrywall`) and make two people owners. This keeps the site from belonging to one person.
3. In the organization, create a new **public** repository named `hvdrywall-site`.
4. Click **Add file, Upload files** and drag in everything inside this folder (including the hidden `.pages.yml` and `.nojekyll` files). Click **Commit changes**.
5. In the repository go to **Settings, Pages**. Under Source choose **Deploy from a branch**, branch `main`, folder `/ (root)`. Save.
6. After a minute your site is live at `https://hvdrywall.github.io/hvdrywall-site/` (your organization name goes first). Check that it works before touching the domain.

GitHub Pages is free for public repositories. Do not put anything private in the repository.

## Point hvdrywall.com at it

1. In **Settings, Pages, Custom domain** type `www.hvdrywall.com` and Save. Tick **Enforce HTTPS** once it lets you.
2. At the company that holds your domain (the registrar), open DNS settings and add:
   - Four `A` records for `@` pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - One `CNAME` record for `www` pointing to `YOUR-ORG.github.io` (just the organization name, no repository name)
3. Remove any old records for `@` or `www` that point elsewhere. DNS changes can take up to 24 hours.
4. Do this only after the new site looks right. Your old site stays live until you switch.

Old addresses like `650Road.html` and `Jerico.html` still work. They forward to the new Projects page.

## Editing the site (everyone on the team)

Use **Pages CMS**: go to https://app.pagescms.org and sign in with GitHub. Pick the repository.

- **Projects**: add, edit or remove projects. Pick photos from the `Images` folder or upload new ones. The first photo is the cover.
- **Contact info and markets**: phone, email, the markets list.

Click Save. The site updates in about a minute. Every change is saved in history, so a mistake can always be undone from the repository's History.

**Adding people:** in Pages CMS open the project and invite their email, and add them as a collaborator in the GitHub repository (Settings, Collaborators). Plan on each editor having their own free GitHub account. Pages CMS works through GitHub, so this is the safest setup.

**Adding a new Market or Scope choice** (the filter buttons come from your projects): edit `.pages.yml` and add a line to the `values` list. In Pages CMS use the Configuration item.

**Page text** (About, Services, home page wording): open the `.html` file on github.com, click the pencil icon, change the words between the tags, and Commit. Or ask Claude to make the change.

## Contact form (free setup, 5 minutes)

1. Go to https://web3forms.com and create a free access key using the email where you want bids sent.
2. In Pages CMS, open **Contact info and markets** and paste the key into **Web3Forms access key**. Save.

Until then the form politely tells people to call or email. The free plan allows a limited number of submissions per month.

## Good to do after launch

- Create a free Google Business Profile for Hudson Valley Drywall and make the name, address and phone match this site.
- Fill in location, general contractor, year and size on each project. Project pages with those details are what bid lists look at.
- Add a link to the new site on your Blue Book listing.
- Check the About page photos and the team names.

## What is in this folder

| Item | What it is |
| --- | --- |
| `index.html`, `services.html`, `Projects.html`, `about.html`, `contact.html` | The pages |
| `data/projects.json`, `data/site.json` | Your projects and contact info (edited through Pages CMS) |
| `css/site.css` | Colors and fonts are at the top of this file |
| `js/site.js` | Menus, filters and the project pop-up |
| `Images/` | Your photos |
| `.pages.yml` | Tells Pages CMS what is editable |

# JobZoneCareer — GitHub Pages starter

A static, responsive job portal for `jobzonecareers.online`.

## Important publishing rule
This starter does **not** scrape LinkedIn or copy job-board content. It publishes only records in `data/jobs.json` whose `status` is `published`. Keep new records as `draft` until a person checks the employer's official careers page, eligibility, location, deadline and application URL. Do not publish the included sample listing.

## Deploy
1. Create a **public** GitHub repository named `jobzonecareer`.
2. Upload all files and folders from this package to the repository root.
3. In Settings → Pages, set Source to **GitHub Actions**.
4. In the repository Settings → Secrets and variables → Actions → Variables, create `SITE_URL` = `https://jobzonecareers.online`.
5. Add your domain under Settings → Pages → Custom domain: `jobzonecareers.online`.
6. GitHub will show the exact DNS records to add at GoDaddy. Use those values exactly; do not guess. Keep existing MX/TXT records used for email.
7. Enable Enforce HTTPS after DNS is verified.

## Add a job
Edit `data/jobs.json`. Copy the sample object structure. Use a unique lowercase `id`, a real employer, accurate information and the employer's official careers URL. Leave `status` as `draft` until reviewed; change to `published` only after verification. Commit the change. The GitHub Actions workflow deploys the site.

## Automatic publishing design
The current reliable MVP automates deployment after a job record is added or updated. It does not automatically discover vacancies from every company because there is no universal, reliable company-career API. For further automation, connect approved employer RSS/ATS feeds or a vetted source to an ingestion workflow, store candidates as drafts, and require human verification before changing status to `published`. Do not scrape LinkedIn or bypass access controls.

## AdSense
The HTML has a comment showing where to place the exact AdSense code after AdSense gives it to you. Do not add a fake publisher ID or ads.txt entry. Apply only when the website has substantial original content, working navigation, accurate policies and no placeholder/demo listings. Approval is not guaranteed.

## Before launch
- Replace the contact email in `contact.html`.
- Rewrite privacy policy to match actual analytics, cookies, ads and consent tools.
- Remove the sample draft from `data/jobs.json` or replace it with verified listings.
- Write substantial original career guides and useful job details.
- Add favicon, social profile links and a sitemap/robots.txt when ready.

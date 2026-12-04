# aol25.com — GitHub Pages starter

This is a small static personal website. It is designed to be hosted free with GitHub Pages and connected to the GoDaddy domain `aol25.com`.

## 1. Create the GitHub repository

1. Sign in to https://github.com/fud3-butsuri
2. Create a new **public** repository named `aol25-site`.
3. Upload `index.html`, `style.css`, and `CNAME` from this folder to the repository root.
4. Commit the files.

## 2. Enable GitHub Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch `main` and folder `/ (root)`, then save.
4. In the **Custom domain** field, enter `aol25.com` and save.
5. Wait for the DNS check to succeed. Then enable **Enforce HTTPS** when the option becomes available.

## 3. Configure DNS at GoDaddy

In GoDaddy, open the domain's DNS management and add these records:

| Type | Name | Value | TTL |
|---|---|---|---|
| A | @ | 185.199.108.153 | 600 seconds or default |
| A | @ | 185.199.109.153 | 600 seconds or default |
| A | @ | 185.199.110.153 | 600 seconds or default |
| A | @ | 185.199.111.153 | 600 seconds or default |
| CNAME | www | fud3-butsuri.github.io | 1 hour or default |

Remove conflicting A, AAAA, or CNAME records for `@` or `www` if they point somewhere else. Do not remove unrelated records, such as MX records used by email.

DNS changes can take time to propagate. GitHub's HTTPS certificate may take additional time to provision.

Official instructions:
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site
- https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## 4. Personalize the page

Edit `index.html`:
- Replace `[Your Name]` with the name you want displayed.
- Replace `YOUR-EMAIL@example.com` with your public contact email.
- Replace the Instagram `href="#"` with your profile URL.
- Replace the CV `href="#"` with the URL of your CV, or upload a PDF to the repository and link to it.
- Update the Zenodo link to your profile if you have one.

The GitHub link is already set to `https://github.com/fud3-butsuri`.

## Notes

- `CNAME` must contain exactly `aol25.com`.
- Keep the repository public for the simplest free GitHub Pages setup.
- The site uses Google Fonts when online, with local system-font fallbacks.
- Do not publish a personal email address unless you are comfortable making it public.

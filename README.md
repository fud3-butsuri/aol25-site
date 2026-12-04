# aol25.com — 1998-style personal homepage

This is a deliberately old-school static homepage: Times New Roman, plain underlined links, simple horizontal rules, table-based alignment, and a repeating blue mosaic tile behind the scrolling page.

## Publish the update

1. Open https://github.com/fud3-butsuri/aol25-site
2. Choose **Add file → Upload files**.
3. Upload and overwrite `index.html` and `style.css`.
4. Upload `blue-tile.png` to the repository root.
5. Keep the existing `CNAME` file unchanged; it must contain `aol25.com`.
6. Commit the changes. GitHub Pages will publish the update automatically.

## Add your own images

- **Main image:** upload your picture to the repository root as `main-photo.jpg`. In `index.html`, find `MAIN IMAGE SLOT` and replace the placeholder `<div>` with the `<img>` example in the adjacent HTML comment.
- **AOL logo:** upload the logo to the repository root as `aol-logo.gif`. Find `AOL LOGO SLOT` and replace its placeholder `<div>` with the `<img>` example in the adjacent HTML comment.

## Add your CVs

Upload the PDF files to the repository root with these exact names:
- `cv-en.pdf` — English CV
- `cv-ja.pdf` — Japanese CV / 履歴書

## Personalize links

In `index.html`, replace `YOUR-EMAIL@example.com` with your email address, replace the Instagram `href="#"` with your profile URL, and change the Zenodo link to your personal Zenodo profile.

The website uses no external libraries or font downloads.

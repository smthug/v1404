# KMT Render Static Website

This folder contains only the public KMT landing page and banner artwork.
It intentionally excludes the Python PS4 host server, command endpoints,
JavaScript bootstrap, exploit stages and payload binaries.

## Render setup

Create a **Static Site**, not a Web Service.

- Git repository: `https://github.com/smthug/v1404`
- Branch: `main` (or the branch you upload this folder to)
- Root Directory: `kmt-render-static-site`
- Build Command: leave blank
- Publish Directory: `.`
- Instance/plan: Static Site (Free)

After uploading this folder into the repository, connect the repository in
Render and use the settings above. Render will provide an `onrender.com`
address and deploy updates after Git pushes.

## Important

This is a static advertisement/information page. The GoldHEN control is not
active here. Do not publish `serve_1404.py` as a public service without a
security redesign and testing.

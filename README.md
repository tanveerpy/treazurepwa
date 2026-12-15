# Treazure Games PWA listing page (preland)

Mobile-only Google Play-style listing page that installs Treazure Games as a PWA
on Android Chrome, reverse-engineered from the reference page's flow.

## How it works
1. Ad click (Instagram/Facebook) -> intent link -> opens in Chrome
2. Listing page loads `manifest.webmanifest` + registers `PwaWorker.js`
   (service worker), making THIS domain installable
3. Page captures Chrome's `beforeinstallprompt`
4. User taps **Install** -> progress bar -> Chrome install popup -> app icon
   on home screen
5. Opening the icon goes to `/pwa/`, which redirects to the offer
   (default `https://www.treazuregames.com/`, with ad tracking params kept)

## Deploy (needs your own domain + HTTPS)
Upload ALL files in this folder to the ROOT of your domain, e.g.
Cloudflare Pages, Netlify, Vercel, or any static host:

    index.html
    manifest.webmanifest
    PwaWorker.js
    icons/icon-192.png, icon-512.png, icon-maskable-512.png
    pwa/index.html

Requirements for Chrome install prompt:
- HTTPS (host must provide SSL)
- Manifest + service worker served from the same domain, at root
- Icons 192px and 512px (included)
- User must open in Chrome on Android (not Instagram in-app browser)

## Ad link (break out of Instagram/Facebook into Chrome)
Replace YOURDOMAIN and tracking params:

    intent://YOURDOMAIN/?utm_medium=paid&utm_source=ig&utm_campaign=YOUR_CAMPAIGN#Intent;scheme=https;action=android.intent.action.VIEW;component=com.android.chrome;package=com.android.chrome;S.browser_fallback_url=https://play.google.com/store/apps/details?id=com.android.chrome;end;

For iOS / other traffic, link directly to https://YOURDOMAIN/

## Edit
- Offer URL, Facebook Pixel ID, progress duration: `CONFIG` at the bottom
  of `index.html`
- App name / icon: `manifest.webmanifest` + `icons/`
- Listing text, prices, screenshots cards: `index.html`
- Push notifications: `PwaWorker.js` already handles push payloads
  `{title, body, url}` — connect your push provider (e.g. VAPID) separately

## Notes
- No fake rating / downloads / reviews are included. Add real numbers only.
- iOS Safari has no install prompt; the page shows Add to Home Screen steps.
- Test on a real Android phone in Chrome: open the domain, tap Install,
  accept, then open the home-screen icon — it should redirect to Treazure.

## GitHub Pages + Actions (free testing host)
Yes — GitHub Pages works, Actions just automates the deploy.
1. Create a public repo, upload ALL files from this folder to the repo root
   (including `.github/workflows/pages.yml`)
2. Repo Settings -> Pages -> Build and deployment -> Source: GitHub Actions
3. Push to `main` (or run the workflow manually) — site goes live at
   https://USERNAME.github.io/REPO/
Paths in this package are relative, so it works under a repo subpath as well
as a custom domain root. Service worker scope will be the repo path.

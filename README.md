# LumiLine website

A plain static site: HTML, one CSS file and a little JavaScript. No framework, no build tools.

## Files
- `index.html`: home page
- `support.html`, `privacy.html`, `terms.html`: required by the App Store (Support URL and Privacy Policy URL)
- `404.html`: page-not-found
- `assets/styles.css`, `assets/site.js`, `assets/favicon.svg`
- `robots.txt`, `sitemap.xml`
- `build.py`: generates the pages. Change text there, then run `python3 build.py`.

## Before launch: replace every placeholder
Search the folder for `PLACEHOLDER`:

    grep -rn PLACEHOLDER .

1. **Domain.** At the top of `build.py`: `DOMAIN` and `APP_STORE_URL` (`EMAIL` is set: mkunal065@gmail.com). Run `python3 build.py`.
2. **App Store button.** Swap the amber buttons for Apple's official "Download on the App Store" badge (Apple Marketing Resources).
3. **Images and videos.** Each striped box says what to put there and at what size.
   Replace the `<div class="ph">…</div>` with `<img src="assets/img/…" alt="…" width="…" height="…" loading="lazy">`
   (use `loading="eager"` only for the hero), or a muted, looping `<video>` with a `poster`.
4. **Done:** the share image (`assets/img/og-image.jpg`), the four "Made for" photos (`assets/img/`, AI mood images, not customers), the favicon and `apple-touch-icon.png`.
5. **"Made by one developer"** note: write it in your own words.
6. Have someone check `privacy.html` and `terms.html` before launch.

## Hosting (free)
Any static host works. The simplest:
- **Cloudflare Pages** or **Netlify**: drag this folder onto their dashboard, then add your domain.
- **GitHub Pages**: push this folder to a repo, turn on Pages.

Then in App Store Connect set:
- Privacy Policy URL: `https://YOUR-DOMAIN/privacy.html`
- Support URL: `https://YOUR-DOMAIN/support.html`
- Marketing URL: `https://YOUR-DOMAIN/`

And in the app (`Store/ProStore.swift` › `LegalLinks`): point `privacy` at the privacy page (`feedbackEmail` is already set).

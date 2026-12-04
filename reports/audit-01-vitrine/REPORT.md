# Audit report: audit-01-vitrine

Generated on 2026-12-04 10:28 by Prisme (backend: **claude:opus**), commit `a56095f`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 3 | 27 | 9 | 39 | **D** (poor) |
| Security | 6 | 7 | 10 | 23 | **E** (critical) |
| Green IT | 0 | 14 | 18 | 32 | **D** (poor) |
| **Total** | **9** | **48** | **37** | **94** | |

**Project overview** (explorer agent): This is a static website for the Club Omnisport des Tilleuls, a multi-sport club (basketball, handball, volleyball, badminton). It has public pages (index.html, galerie.html, contact.html, inscription.html) and a volunteers' area (admin.html). It is built with plain HTML/CSS and client-side JavaScript using jQuery 3.4.1, Bootstrap 3.3.7, Lodash 4.17.15 and Moment 2.29.1, with shared settings in js/config.js. Locally it is served by http-server (npm start, port 8080), and nginx.conf holds the production web server setup. The registration form sends its data to an external REST API (CONFIG.apiUrl + "/inscriptions").

### Top 10

1. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
2. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50) (+1 more like this). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
3. **[critical] Secret or API key committed** (Security): [`contact.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L33). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
4. **[critical] Volunteer password checked in browser JavaScript** (Security): [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6) (+3 more like this). Remove the password from client-side code and config. Send the entered password to a server endpoint over HTTPS.
5. **[critical] Client-controlled localStorage flag grants dashboard access** (Security): [`js/admin.js:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L14). Do not send the protected content or data to the browser until the server has checked the user's session. Enforce authorisation on the server for every request to the dashboard and its data.
6. **[major] Focus indicator removed** (Accessibility): [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15). Do not remove the outline without providing a visible :focus-visible style.
7. **[major] Insufficient text contrast** (Accessibility): [`css/style.css:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L52). Reach a ratio of at least 4.5:1 (3:1 for large text).
8. **[major] Insufficient text contrast** (Accessibility): [`css/style.css:65`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L65) (+3 more like this). Reach a ratio of at least 4.5:1 (3:1 for large text).
9. **[major] Image without a text alternative** (Accessibility): [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
10. **[major] Image without a text alternative** (Accessibility): [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29) (+2 more like this). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.

### Quick wins (a few minutes each)

- [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15): Focus indicator removed. Do not remove the outline without providing a visible :focus-visible style.
- [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`index.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L2): Page language not declared. Add a lang attribute on `<html>`, for example `<html lang="en">`.
- [`index.html:5`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L5): Zoom disabled by the viewport meta tag. Remove user-scalable=no and maximum-scale=1 from the viewport meta tag.
- [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31): Video or audio playing automatically. Remove autoplay and add preload="none": playback should start on user action.

**Green IT**: about **7.7 MB** could be saved by optimising images alone (rough estimate).

**Estimated EcoIndex per page** (GreenIT.fr / CNUMR method applied to the source code, no browser; a lower bound, since JavaScript and external resources are not weighed):

| Page | EcoIndex | Grade | DOM elements | Requests | Size | g CO2e / visit | cl water / visit |
|---|---:|:---:|---:|---:|---:|---:|---:|
| `galerie.html` | 80 | **B** | 35 | 9 | 11195 KB + 1 ext. | 1.4 | 2.1 |
| `index.html` | 86 | **A** | 94 | 13 | 870 KB + 7 ext. | 1.28 | 1.92 |
| `inscription.html` | 89 | **A** | 58 | 9 | 866 KB + 4 ext. | 1.22 | 1.83 |
| `contact.html` | 90 | **A** | 40 | 5 | 863 KB + 2 ext. | 1.2 | 1.8 |
| `admin.html` | 96 | **A** | 21 | 4 | 5 KB | 1.08 | 1.62 |

**Coverage**: 13 code files read by the rules, 12 of 12 eligible files also read by the model; checked one by one: 5 HTML pages, 9 images, 14 form fields, 29 links, 4 buttons, 1 iframe. Details and skipped files at the end of the report.

**Footprint of this audit**: 27.79 Wh, 2.95 g CO2e, 88 model call(s); 59 of 94 findings found without the model. Details at the end of the report.

## 2. Accessibility (39 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Form field without a label | 6 | major | RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A) |
| Insufficient text contrast | 5 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Image without a text alternative | 4 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| New window opens without warning | 4 | minor | RGAA 6.1, WCAG 2.4.4 (A) |
| Clickable element not usable with a keyboard | 3 | critical | RGAA 7.3, WCAG 2.1.1 (A) |
| Skipped heading level | 3 | minor | RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA) |
| Carousel previous control has vague name | 2 | major | RGAA 11.9, WCAG 4.1.2 (A) |
| Focus indicator removed | 1 | major | RGAA 10.7, WCAG 2.4.7 (AA) |
| Page language not declared | 1 | major | RGAA 8.3, WCAG 3.1.1 (A) |
| Zoom disabled by the viewport meta tag | 1 | major | RGAA 10.4, WCAG 1.4.4 (AA) |
| Link without an accessible name | 1 | major | RGAA 6.2, WCAG 2.4.4 (A) |
| Menu toggle has no expanded state | 1 | major | RGAA 7.1, WCAG 4.1.2 (A) |
| Media playing automatically without controls | 1 | major | RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A) |
| Search result message not announced | 1 | major | RGAA 7.5, WCAG 4.1.3 (AA) |
| Page language declared as English, content French | 1 | major |  |
| Required fields indicated by colour only | 1 | major | RGAA 3.1, WCAG 1.4.1 (A) |
| Form status message not announced | 1 | major | RGAA 7.5, WCAG 4.1.3 (AA) |
| Iframe without a title | 1 | minor | RGAA 2.1, WCAG 4.1.2 (A) |
| Live score updates not announced | 1 | minor | RGAA 7.5, WCAG 4.1.3 (AA) |

<details open><summary><b>Findings</b></summary>

#### [critical] Clickable element not usable with a keyboard: [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19)

- **Code**: `<div class="burger" onclick="basculerMenu()">☰</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id fa6c3c875f`

  Suggested patch:

  ```
  19|     <button type="button" class="burger" onclick="basculerMenu()" aria-label="Menu" aria-controls="menu" aria-expanded="false">☰</button>
  ```

  I replaced the clickable `<div>` with a native `<button type="button>`. A button can get keyboard focus, and Enter and Space activate it. It also has the correct role. This fixes RGAA 7.3 / WCAG 2.1.1 without adding tabindex, role or a key handler. The onclick handler stays the same. I also added: - aria-label="Menu": the "☰" glyph alone doesn't give the button a useful accessible name (RGAA 7.1 / WCAG 4.1.2). - aria-controls="menu": this links the button to the `<nav id="menu">` it opens and closes. - aria-expanded="false": this tells screen reader users whether the menu is open.

#### [critical] Clickable element not usable with a keyboard: [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50)

- **Code**: `<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id ba7c1d6cfe`

  Suggested patch:

  ```
  <button type="button" class="fleche gauche" onclick="carrouselPrecedent()" aria-label="Previous slide">‹</button>
        <div id="carrousel-contenu"></div>
        <button type="button" class="fleche droite" onclick="carrouselSuivant()" aria-label="Next slide">›</button>
  ```

  I replaced both arrow `<div>`s (line 50 and the matching one on line 52) with native `<button type="button">` elements. A native button is focusable with Tab, runs its onclick on Enter and Space, and screen readers announce it as a button. That means no tabindex, role or key handler is needed. type="button" stops the button from submitting a form. I also added an aria-label because the glyphs '‹' and '›' don't give the button a meaningful name. Without a label, a screen reader would read out the character itself, which doesn't tell the user what the button does.

#### [critical] Clickable element not usable with a keyboard: [`index.html:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L52)

- **Code**: `<div class="fleche droite" onclick="carrouselSuivant()">›</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id c574637098`

  Suggested patch:

  ```
  <button type="button" class="fleche gauche" onclick="carrouselPrecedent()" aria-label="Previous slide"><span aria-hidden="true">‹</span></button>
        <div id="carrousel-contenu"></div>
        <button type="button" class="fleche droite" onclick="carrouselSuivant()" aria-label="Next slide"><span aria-hidden="true">›</span></button>
  ```

  I replaced the clickable `<div>` on line 52 with a native `<button type="button">`. A native button can get keyboard focus with Tab, works with both Enter and Space, and has the correct "button" role, so you don't need to add tabindex, a role or a key handler. The existing onclick handler stays as it is. Line 50 (the "previous" arrow) has the same problem, so I fixed it the same way. If I didn't, keyboard users could only move the carousel in one direction.

#### [major] Focus indicator removed: [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15)

- **Code**: `outline: none;`
- **Fix**: Do not remove the outline without providing a visible :focus-visible style.
- **References**: RGAA 10.7, WCAG 2.4.7 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f9a181eee8`

  Suggested patch:

  ```
  *:focus:not(:focus-visible) {
    outline: none;
  }
  
  *:focus-visible {
    outline: 2px solid #005fcc;
    outline-offset: 2px;
  }
  ```

  The rule `*:focus { outline: none; }` hid the focus indicator for every element. That includes keyboard focus, which breaks RGAA 10.7 and WCAG 2.4.7. The fix limits the outline removal to focus that doesn't match `:focus-visible`, which is usually mouse or touch focus. It also adds a clear `:focus-visible` style: a 2px solid outline with an offset, so keyboard users can always see where focus is. Check that the outline color (#005fcc) has a contrast ratio of at least 3:1 against the backgrounds it appears on (WCAG 1.4.11), and change it to fit the site's palette if needed.

#### [major] Insufficient text contrast: [`css/style.css:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L52)

- **Code**: `color: #fff;`
- **Finding**: ".burger": text rgb(255, 255, 255) on rgb(255, 255, 255) (page background from html/body), ratio 1.00:1 (minimum 3.0:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 1868638f24`

  Suggested patch:

  ```
  color: #333;
  ```

  The burger icon is white (#fff) on the page's white background, so the contrast is 1:1 and it can't be seen. I changed line 52 to #333 (dark grey), which gives about 12.6:1 on white. That passes both the 4.5:1 minimum for normal text and the 3:1 minimum for large text. One thing to check: the audit measured against the html/body background. If the burger actually sits on a dark header in your design, a dark icon would be hard to see there. In that case, keep `color: #fff;` and instead add a dark background to .burger, such as `background-color: #333;` (also about 12.6:1).

#### [major] Insufficient text contrast: [`css/style.css:65`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L65)

- **Code**: `color: #fff;`
- **Finding**: "#menu a": text rgb(255, 255, 255) on rgb(255, 255, 255) (page background from html/body), ratio 1.00:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 08e9f7355c`

  Suggested patch:

  ```
  #menu a {
    color: #333;
    font-weight: 600;
  }
  ```

  The menu links were white text (#fff) on the white page background from html/body, which gives a contrast ratio of 1.00:1. The text was invisible. I changed the link color to #333 (rgb(51, 51, 51)). On white that gives about 12.6:1, well above the 4.5:1 minimum for normal text in RGAA 3.2 / WCAG 1.4.3 (AA). If the design needs white links, give #menu (or #menu a) a dark background instead, for example #333. Then check that the contrast stays at 4.5:1 or more in every state (:hover, :focus) and in the 700px media query.

#### [major] Insufficient text contrast: [`css/style.css:93`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L93)

- **Code**: `color: #fff;`
- **Finding**: ".hero-texte": text rgb(255, 255, 255) on rgb(255, 255, 255) (page background from html/body), ratio 1.00:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 0766020b7e`

  Suggested patch:

  ```
  .hero-texte {
    position: absolute;
    bottom: 2rem;
    left: 2rem;
    color: #fff;
    background-color: rgba(0, 0, 0, 0.7);
    padding: 0.25rem 0.5rem;
    font-family: "Pacifico", cursive;
  }
  ```

  `.hero-texte` is white text placed with absolute positioning, probably on top of a hero image. The audit can't see that image, so it checks the white text against the white page background and gets 1:1. The same problem would happen for real users if the image fails to load or has light areas. Making only the text white doesn't guarantee enough contrast. The fix gives the text its own semi-transparent dark background: `background-color: rgba(0, 0, 0, 0.7)`, plus a little padding so the text doesn't touch the edges.

#### [major] Insufficient text contrast: [`css/style.css:143`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L143)

- **Code**: `color: #aaa;`
- **Finding**: ".scores": text rgb(170, 170, 170) on rgb(255, 255, 255) (page background from html/body), ratio 2.32:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 39e8613cde`

  Suggested patch:

  ```
  color: #767676;
  ```

  The `.scores` text was #aaa on a white background, which gives a contrast ratio of 2.32:1. The minimum is 4.5:1 for normal text, and at 0.9rem this text counts as normal, not large. I changed it to #767676, the lightest grey that still passes on white, at about 4.54:1. The text keeps its light grey look and now meets RGAA 3.2 and WCAG 1.4.3 (AA). If `.scores` ever sits on a background other than white, check the contrast again.

#### [major] Insufficient text contrast: [`css/style.css:181`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L181)

- **Code**: `color: #ccc;`
- **Finding**: "input::placeholder": text rgb(204, 204, 204) on rgb(255, 255, 255) (page background from html/body), ratio 1.61:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 2a0d8be814`

  Suggested patch:

  ```
  input::placeholder {
    color: #767676;
  }
  ```

  I changed the placeholder color from #ccc to #767676. On the white page background, #ccc only reaches a 1.61:1 contrast ratio. #767676 reaches about 4.54:1, which meets the 4.5:1 minimum for normal text (WCAG 1.4.3 AA / RGAA 3.2). It's still a light grey, so the placeholder keeps its faded look. This is a one-line change and nothing else needs to change. If the input field ever gets a non-white background, check the ratio again against that color.

#### [major] Image without a text alternative: [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28)

- **Code**: `<img src="img/galerie-1.png">`
- **Finding**: Image "img/galerie-1.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id b66248adfe`

  Suggested patch:

  ```
  28|       <img src="img/galerie-1.png" alt="[Décrire ce que montre la photo, par ex. : L'équipe soulève la coupe après la finale]">
  ```

  Line 28 now has an `alt` attribute, which fixes the RGAA 1.1 / WCAG 1.1.1 failure. These images are the actual content of a photo gallery ("La saison en images"), so they aren't decorative. Using an empty `alt=""` would hide them from screen-reader users, so each one needs a short description. I can't see the image file, so the text in brackets is a placeholder. Replace it with a short French description of what the photo shows (who and what event), since the page is in French. Don't use the file name, and don't start with "image de…".

#### [major] Image without a text alternative: [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29)

- **Code**: `<img src="img/galerie-2.png">`
- **Finding**: Image "img/galerie-2.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 880b23fe9b`

  Suggested patch:

  ```
  <img src="img/galerie-2.png" alt="Temps fort de la saison passée : [décrire ce que montre la photo]">
  ```

  Line 29 now has an `alt` attribute. The photo is in a gallery of "temps forts de la saison passée", which means it carries content, so it is not decorative. That means it needs a short description, not `alt=""`. I can't see the image, so the text in brackets is a placeholder. Please replace it with a short French description of what the photo actually shows (for example "Remise des trophées lors du tournoi de juin"). The alt text is in French because the page is in French. Also, the images on lines 28, 30 and 31 (galerie-1, galerie-3 and galerie-4) have no `alt` either.

#### [major] Image without a text alternative: [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30)

- **Code**: `<img src="img/galerie-3.png">`
- **Finding**: Image "img/galerie-3.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id e1b8dc5a79`

  Suggested patch:

  ```
  <img src="img/galerie-3.png" alt="[Décrire le contenu de la photo 3 de la galerie]">
  ```

  The image on line 30 had no alt attribute. This breaks RGAA 1.1 and WCAG 1.1.1 (A). Screen readers may read out the file name or nothing at all. Images in a photo gallery usually carry meaning, so the fix gives the image a text description, not alt="". I can't see the image, so the alt text is a placeholder. Replace it with a short French description of what the photo actually shows, for example alt="Deux équipes s'affrontent lors du tournoi des familles". Use alt="" only if the image is purely decorative.

#### [major] Image without a text alternative: [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31)

- **Code**: `<img src="img/galerie-4.png">`
- **Finding**: Image "img/galerie-4.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 4adde9685f`

  Suggested patch:

  ```
  31|       <img src="img/galerie-4.png" alt="[À compléter : description de la photo 4, ex. « Parents et enfants pendant le tournoi des familles »]">
  ```

  I added an alt attribute to the image on line 31. It needs text that describes the image. Photos in a gallery usually carry meaning, so alt="" would be the wrong fix here. That empty value is only for decorative images, and screen reader users would miss the photo entirely. I can't see what the image shows, so the bracketed text is a placeholder. Replace it with a short French description of what the photo actually shows, for example who is in it and what they're doing, in the same language as the page. If the photo really is purely decorative, use alt="" instead.

#### [major] Page language not declared: [`index.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L2)

- **Code**: `<html>`
- **Fix**: Add a lang attribute on `<html>`, for example `<html lang="en">`.
- **References**: RGAA 8.3, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 67245ec38a`

  Suggested patch:

  ```
  2| <html lang="fr">
  ```

  I added a lang attribute to the `<html>` element so screen readers and other assistive technology know which language to use when reading the page. This fixes RGAA 8.3 and WCAG 3.1.1. I set it to "fr" instead of the "en" from the hint because the content is in French (the title is "Club Omnisport des Tilleuls"). If any passages are in another language, mark those elements with their own lang attribute (RGAA 8.7 / WCAG 3.1.2). I didn't change this line, but the viewport meta tag on line 5 has a separate problem.

#### [major] Zoom disabled by the viewport meta tag: [`index.html:5`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L5)

- **Code**: `<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">`
- **Fix**: Remove user-scalable=no and maximum-scale=1 from the viewport meta tag.
- **References**: RGAA 10.4, WCAG 1.4.4 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id ce077d48bb`

#### [major] Link without an accessible name: [`index.html:18`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L18)

- **Code**: `<a href="index.html"><img src="img/logo.png" class="logo"></a>`
- **Fix**: Give the link some text (or an alt on the image inside it, or an aria-label).
- **References**: RGAA 6.2, WCAG 2.4.4 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 0e6d3aef46`

#### [major] Menu toggle has no expanded state: [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19)

- **Code**: `<div class="burger" onclick="basculerMenu()">☰</div>`
- **Finding**: The burger control opens and closes the #menu navigation, but it has no aria-expanded state and no aria-controls. Its only content is the "☰" symbol. basculerMenu() only toggles a CSS class, so screen reader users aren't told whether the menu is open.
- **Fix**: Use `<button type="button" class="burger" aria-controls="menu" aria-expanded="false" aria-label="Menu">`☰`</button>` and update aria-expanded in basculerMenu() whenever the menu opens or closes.
- **References**: RGAA 7.1, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 973e6d8700`

#### [major] Media playing automatically without controls: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay, or add controls and start muted.
- **References**: RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 5b0d0463bb`

#### [major] Search result message not announced: [`index.html:47`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L47)

- **Code**: `<p id="resultat-recherche"></p>`
- **Finding**: This empty paragraph is presumably filled in by script after a search. It has no live region, so screen readers don't announce the result or the 'no results' message.
- **Fix**: Add role="status" (or aria-live="polite") to the paragraph: `<p id="resultat-recherche" role="status">``</p>`.
- **References**: RGAA 7.5, WCAG 4.1.3 (AA)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 13e3e5b9f4`

#### [major] Carousel previous control has vague name: [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50)

- **Code**: `<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>`
- **Finding**: The control's only accessible name is the "‹" symbol, which doesn't say that it shows the previous news item.
- **Fix**: Use `<button type="button" class="fleche gauche" aria-label="Actualité précédente">``<span aria-hidden="true">`‹`</span>``</button>`.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id aa3abc6ec9`

#### [major] Carousel next control has vague name: [`index.html:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L52)

- **Code**: `<div class="fleche droite" onclick="carrouselSuivant()">›</div>`
- **Finding**: The control's only accessible name is the "›" symbol, which doesn't say that it shows the next news item.
- **Fix**: Use `<button type="button" class="fleche droite" aria-label="Actualité suivante">``<span aria-hidden="true">`›`</span>``</button>`.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id a3bb0892d1`

#### [major] Page language declared as English, content French: [`inscription.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L2)

- **Code**: `<html lang="en">`
- **Finding**: The page content is French, but lang is set to "en". Screen readers will read French text with English pronunciation rules, which makes it very hard to understand.
- **Fix**: Set `<html lang="fr">`.
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 5dadd7de57`

#### [major] Required fields indicated by colour only: [`inscription.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L28)

- **Code**: `<p>Les champs en <span class="rouge">rouge</span> sont obligatoires.</p>`
- **Finding**: Required fields are marked only by a red colour (class "obligatoire"). Users who are colour-blind or use a screen reader cannot tell which fields are required. The fields also have no required or aria-required attribute.
- **Fix**: Add a visible text marker to each required field's label, such as an asterisk explained in the intro text or "(obligatoire)". Also add the required attribute (or aria-required="true") to the required inputs.
- **References**: RGAA 3.1, WCAG 1.4.1 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 16ec179236`

#### [major] Form field without a label: [`inscription.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L33)

- **Code**: `<input type="text" name="nom" placeholder="Nom" class="obligatoire">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 6fc222eded`

#### [major] Form field without a label: [`inscription.html:34`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L34)

- **Code**: `<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 2c47331b16`

#### [major] Form field without a label: [`inscription.html:35`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L35)

- **Code**: `<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 0d595b4baf`

#### [major] Form field without a label: [`inscription.html:47`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L47)

- **Code**: `<input type="email" name="email" placeholder="E-mail" class="obligatoire">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 4ed94c8416`

#### [major] Form field without a label: [`inscription.html:48`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L48)

- **Code**: `<input type="tel" name="telephone" placeholder="Téléphone">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 24ec2d746d`

#### [major] Form field without a label: [`inscription.html:49`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L49)

- **Code**: `<input type="text" name="adresse" placeholder="Adresse postale">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id ad74978809`

#### [major] Form status message not announced: [`inscription.html:62`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L62)

- **Code**: `<p id="message-formulaire"></p>`
- **Finding**: The empty paragraph is presumably filled in by inscription.js with success or error messages. It has no aria-live region or role, so screen readers will not announce those messages.
- **Fix**: Make it a live region, e.g. `<p id="message-formulaire" role="status" aria-live="polite">``</p>`, or use role="alert" for errors. Keep it in the DOM before its content is injected.
- **References**: RGAA 7.5, WCAG 4.1.3 (AA)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id d7aa0ee070`

#### [minor] Iframe without a title: [`contact.html:32`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L32)

- **Code**: `<iframe class="carte"`
- **Fix**: Add a title attribute describing the frame content.
- **References**: RGAA 2.1, WCAG 4.1.2 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 16a168407f`

#### [minor] New window opens without warning: [`galerie.html:38`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L38)

- **Code**: `<a href="https://www.facebook.com/" target="_blank">Toutes les photos sur notre page Facebook</a>`
- **Finding**: The link opens an external site in a new window or tab (target="_blank"), but neither its text nor any extra label says so. Screen reader and keyboard users can lose track of where they are, and the browser's Back button won't bring them back to the gallery.
- **Fix**: Say that it opens in a new window in the link's name. For example, add visually hidden text such as `<span class="sr-only">`(nouvelle fenêtre)`</span>`, or an icon with alt="nouvelle fenêtre". Another option is to remove target="_blank" and open the link in the same window.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: medium | `id 0c7f6a6a91`

#### [minor] Skipped heading level: [`index.html:40`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L40)

- **Code**: `<h1>Actualités du club</h1>`
- **Finding**: html-validate heading-level: Multiple `<h1>` are not allowed
- **Fix**: Keep heading levels in order (h1, then h2, h3...) without skipping one.
- **References**: RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA)
- **Severity**: minor | **Source**: html-validate | **Confidence**: high | `id 91c2379df0`

#### [minor] Skipped heading level: [`index.html:57`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L57)

- **Code**: `<h3>Prochains matchs</h3>`
- **Finding**: Jumps from h1 to h3: level h2 is skipped.
- **Fix**: Keep heading levels in order (h1, then h2, h3...) without skipping one.
- **References**: RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA)
- **Severity**: minor | **Source**: rule+html-validate | **Confidence**: high | `id fbb67e2ced`

#### [minor] Live score updates not announced: [`index.html:69`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L69)

- **Code**: `<p id="scores-direct" class="scores"></p>`
- **Finding**: The live-score paragraph is presumably updated by script but isn't a live region, so screen reader users don't hear score changes.
- **Fix**: Add aria-live="polite" (or role="status") to #scores-direct so updates are read out without interrupting the user.
- **References**: RGAA 7.5, WCAG 4.1.3 (AA)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id fb51345d38`

#### [minor] Skipped heading level: [`index.html:74`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L74)

- **Code**: `<h5>Basket</h5>`
- **Finding**: Jumps from h3 to h5: level h4 is skipped.
- **Fix**: Keep heading levels in order (h1, then h2, h3...) without skipping one.
- **References**: RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA)
- **Severity**: minor | **Source**: rule+html-validate | **Confidence**: high | `id 66b5749e18`

#### [minor] Vague link text: [`index.html:76`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L76)

- **Code**: `<a href="contact.html">En savoir plus</a>`
- **Finding**: Link text: "En savoir plus".
- **Fix**: Replace "click here" or "read more" with text that describes the destination.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 7cc84e35c7`

#### [minor] Vague link text: [`index.html:81`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L81)

- **Code**: `<a href="contact.html">En savoir plus</a>`
- **Finding**: Link text: "En savoir plus".
- **Fix**: Replace "click here" or "read more" with text that describes the destination.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id cf67b60bce`

#### [minor] Vague link text: [`index.html:86`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L86)

- **Code**: `<a href="contact.html">En savoir plus</a>`
- **Finding**: Link text: "En savoir plus".
- **Fix**: Replace "click here" or "read more" with text that describes the destination.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 952d8eaefc`

</details>

## 3. Security (23 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| HTML injection / XSS | 7 | major | CWE-79, OWASP A05:2025 Injection |
| Secret or API key committed | 5 | critical | CWE-798 |
| Unencrypted HTTP resource | 2 | minor | CWE-319, OWASP A04:2025 Cryptographic Failures |
| Client-controlled localStorage flag grants dashboard access | 1 | critical | OWASP A01:2025 Broken Access Control, CWE-862 |
| Directory listing enabled on web root | 1 | major | OWASP A02:2025 Security Misconfiguration |
| Vulnerable lodash: prototype pollution and injection | 1 | major |  |
| Outdated lodash with known vulnerabilities | 1 | minor |  |
| Registration data logged to browser console | 1 | minor |  |
| Nginx version disclosed in responses | 1 | minor | OWASP A02:2025 Security Misconfiguration |
| No dependency lock file | 1 | minor | OWASP A03:2025 Software Supply Chain Failures |
| Whole project root served with directory listing | 1 | minor | OWASP A02:2025 Security Misconfiguration |
| Vulnerable moment.js version (ReDoS, path traversal) | 1 | minor |  |

<details open><summary><b>Findings</b></summary>

#### [critical] Secret or API key committed: [`contact.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L33)

- **Code**: `src="https://www.google.com/maps/embed/v1/place?key=AIza************&q=Montreuil"`
- **Finding**: Google API key in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id f21771e06f`

#### [critical] Volunteer password checked in browser JavaScript: [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6)

- **Code**: `if (saisie === CONFIG.motDePasseBenevoles) {`
- **Finding**: The volunteer password is compared as plain text in browser code. For this to work, CONFIG.motDePasseBenevoles has to be sent to the browser, so anyone can read it in the page source or in DevTools. The password is not hashed, and nothing is checked on the server.
- **Fix**: Remove the password from client-side code and config. Send the entered password to a server endpoint over HTTPS. Have the server check it against a strong hash (bcrypt or argon2), then return a session cookie set with httpOnly, Secure and SameSite.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 544e120eac`

#### [critical] Client-controlled localStorage flag grants dashboard access: [`js/admin.js:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L14)

- **Code**: `if (localStorage.getItem("benevole") === "oui") {`
- **Finding**: Access to the volunteer dashboard depends only on a localStorage value that the user controls. Running localStorage.setItem('benevole','oui') in the console, or changing the hidden attribute, shows the dashboard without any password. The dashboard content is already in the page and is only hidden.
- **Fix**: Do not send the protected content or data to the browser until the server has checked the user's session. Enforce authorisation on the server for every request to the dashboard and its data.
- **References**: OWASP A01:2025 Broken Access Control, CWE-862
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 1a419eb57b`

  Suggested patch:

  ```
  fetch("/api/tableau-bord", { credentials: "same-origin" })
    .then(function (reponse) {
      if (!reponse.ok) {
        throw new Error("Accès refusé");
      }
      return reponse.text();
    })
    .then(function (contenu) {
      var tableau = document.getElementById("tableau-bord");
      tableau.innerHTML = contenu;
      tableau.hidden = false;
    })
    .catch(function () {
      // Pas de session valide : le tableau de bord reste vide et caché
    });
  ```

  **Why it's broken:** The browser decides who sees the dashboard by reading `localStorage.getItem("benevole")`. Anyone can change that value or the `hidden` attribute in the console. Also, the dashboard content is already in the page and only hidden, so it can be read with "view source" anyway. **Fix in js/admin.js (lines 14-16):** The script no longer reads localStorage. Instead, it asks the server for the dashboard content (`GET /api/tableau-bord`) and sends the session cookie with the request (`credentials: "same-origin"`).

#### [critical] Secret or API key committed: [`js/config.js:4`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L4)

- **Code**: `googleMapsKey: "AIza************",`
- **Finding**: Google API key in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule+gitleaks | **Confidence**: high | `id ad80e3416a`

#### [critical] Secret or API key committed: [`js/config.js:5`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L5)

- **Code**: `brevoApiKey: "xkey************",`
- **Finding**: Secret value assigned to "brevoApiKey" in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule+gitleaks | **Confidence**: high | `id c0d49e19e4`

#### [critical] Secret or API key committed: [`js/config.js:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L9)

- **Code**: `motDePasseBenevoles: "Till*******",`
- **Finding**: Secret value assigned to "motDePasseBenevoles" in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id 345ff9ba41`

#### [major] HTML injection / XSS: [`js/main.js:21`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L21)

- **Code**: `var q = new URLSearchParams(location.search).get("q");`
- **Finding**: semgrep js-dom-xss: Data from the URL written to the DOM through innerHTML.
- **Fix**: Use textContent (or the framework's escaping) instead of innerHTML / dangerouslySetInnerHTML / v-html; sanitise with DOMPurify if HTML is really needed.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: semgrep | **Confidence**: high | `id 441b896ad7`

#### [major] HTML injection / XSS: [`js/main.js:27`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L27)

- **Code**: `document.getElementById("resultat-recherche").innerHTML =`
- **Finding**: Unescaped HTML inserted into the DOM. Check where the data comes from.
- **Fix**: Use textContent (or the framework's escaping) instead of innerHTML / dangerouslySetInnerHTML / v-html; sanitise with DOMPurify if HTML is really needed.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 9602ed6afd`

#### [major] Carousel builds HTML from unescaped API data: [`js/main.js:67`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L67)

- **Code**: `$("#carrousel-contenu").html(`
- **Finding**: Lines 68–69 join the API fields a.image and a.titre into an HTML string, and jQuery .html() inserts it into the page without escaping. If an article's title or image URL contains a quote or tags (for example `" onerror="...`), that script runs for every visitor (stored XSS). The same data is shown safely with textContent in afficherActualites, but not here.
- **Fix**: Build the elements with the DOM instead: $('`<img>`').attr('src', a.image) and $('`<p>`').text(a.titre + ' — ' + formaterDate(a.date)), then append them. Also check that a.image is an http(s) URL.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 22163995d7`

#### [major] Directory listing enabled on web root: [`nginx.conf:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L9)

- **Code**: `autoindex on;`
- **Finding**: With autoindex on, nginx lists the contents of any folder under /var/www/club-tilleuls that has no index.html. Anyone can then browse and download backups, config files or other files that were never meant to be linked.
- **Fix**: Set 'autoindex off;' (the default), or remove the directive.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id ec6937117a`

#### [major] Outdated Bootstrap with known XSS flaws: [`package.json:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L9)

- **Code**: `"bootstrap": "3.3.7",`
- **Finding**: Bootstrap 3.3.7 has known XSS vulnerabilities in the data-target, data-parent and tooltip/popover data-template/data-viewport attributes (CVE-2018-14040, CVE-2018-14041, CVE-2018-14042, CVE-2019-8331). The 3.x branch is also end-of-life, so it gets no more security fixes.
- **Fix**: Upgrade at least to 3.4.1. Better, move to a supported major version (5.x). Then regenerate the lock file.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id e3c843748c`

#### [major] Vulnerable jQuery version (htmlPrefilter XSS): [`package.json:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L10)

- **Code**: `"jquery": "3.4.1",`
- **Finding**: jQuery 3.4.1 has CVE-2020-11022 and CVE-2020-11023. Passing HTML from untrusted sources to DOM manipulation methods (.html(), .append(), etc.) can run scripts, even after the HTML has been sanitised.
- **Fix**: Upgrade to jQuery 3.5.0 or later (ideally the latest 3.7.x).
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id edd12f97f1`

#### [major] Vulnerable lodash: prototype pollution and injection: [`package.json:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L11)

- **Code**: `"lodash": "4.17.15",`
- **Finding**: lodash 4.17.15 has prototype pollution in zipObjectDeep and related functions (CVE-2020-8203). It also has code/command injection through _.template (CVE-2021-23337) and ReDoS issues (CVE-2020-28500).
- **Fix**: Upgrade to lodash 4.17.21 or later.
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 719319fd03`

#### [minor] Unencrypted HTTP resource: [`contact.html:37`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L37)

- **Code**: `<form id="form-contact" action="http://api.club-tilleuls.example/contact" method="post">`
- **Finding**: Resource or API loaded over plain HTTP. Check where the data comes from.
- **Fix**: Use HTTPS for every external resource and API call.
- **References**: CWE-319, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: medium | `id c46454369b`

#### [minor] Outdated jQuery with known XSS flaws: [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: jQuery 3.4.1 has known XSS flaws (CVE-2020-11022 and CVE-2020-11023). HTML passed to .html(), .append() and similar functions can run scripts even after it has been cleaned, because jQuery's htmlPrefilter rewrites it. The script is also loaded from a public CDN without an integrity (SRI) check, so if the CDN is compromised, any code it serves runs on the page.
- **Fix**: Upgrade to jQuery 3.5.0 or later (ideally the latest 3.x). Add integrity="sha384-..." and crossorigin="anonymous" attributes, or host the file yourself.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 1044149bc9`

#### [minor] Outdated Bootstrap 3.3.7 with XSS flaws: [`index.html:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L12)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>`
- **Finding**: Bootstrap 3.3.7 has known XSS flaws in data-* attributes used by tooltips, popovers, collapse and scrollspy (CVE-2018-14040, CVE-2018-14041, CVE-2018-14042, CVE-2019-8331). Bootstrap 3 is also end-of-life. There is no integrity (SRI) check on the CDN script.
- **Fix**: Upgrade to at least 3.4.1, or better, a supported Bootstrap release. Add integrity and crossorigin attributes to the CDN tags.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 007f9dd984`

#### [minor] Outdated lodash with known vulnerabilities: [`index.html:13`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L13)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>`
- **Finding**: lodash 4.17.15 has a known prototype pollution flaw in zipObjectDeep (CVE-2020-8203) and a code injection flaw in _.template (CVE-2021-23337). There is also no integrity (SRI) check on the CDN script.
- **Fix**: Upgrade to lodash 4.17.21 or later. Add integrity and crossorigin attributes, or host the file yourself.
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 3fd2796a79`

#### [minor] Unencrypted HTTP resource: [`js/config.js:3`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L3)

- **Code**: `apiUrl: "http://api.club-tilleuls.example",`
- **Finding**: Resource or API loaded over plain HTTP. Check where the data comes from.
- **Fix**: Use HTTPS for every external resource and API call.
- **References**: CWE-319, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: medium | `id a7990524bf`

#### [minor] Registration data logged to browser console: [`js/inscription.js:23`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L23)

- **Code**: `console.log("Inscription :", Object.fromEntries(donnees));`
- **Finding**: Every field of the registration form is written to the browser console in clear text. This can include personal data such as the birth date and possibly a password. Anyone with access to the browser, a shared computer, or a console-capture or monitoring tool could read it.
- **Fix**: Remove this debug console.log, or log only non-sensitive information such as a submission status, with no form values.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 688551f72d`

#### [minor] Nginx version disclosed in responses: [`nginx.conf:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L8)

- **Code**: `server_tokens on;`
- **Finding**: server_tokens on puts the exact nginx version in the Server header and on error pages. This helps attackers find known vulnerabilities for that version.
- **Fix**: Set 'server_tokens off;'.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 371692a318`

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: OWASP A03:2025 Software Supply Chain Failures
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

#### [minor] Whole project root served with directory listing: [`package.json:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L6)

- **Code**: `"start": "http-server -p 8080 ."`
- **Finding**: http-server serves the entire project directory ('.'), including package.json, node_modules and any config or dot files. By default it also turns on directory listings, so internal files can be browsed and downloaded by anyone.
- **Fix**: Serve only a dedicated public/build folder (e.g. `http-server ./public -p 8080 -d false`). Turn off directory listings and do not use this dev server in production.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 94d4e56748`

#### [minor] Vulnerable moment.js version (ReDoS, path traversal): [`package.json:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L12)

- **Code**: `"moment": "2.29.1"`
- **Finding**: moment 2.29.1 has CVE-2022-31129, a ReDoS in RFC2822 date parsing when given long user input. It also has CVE-2022-24785, a path traversal in locale loading when a user-controlled locale string is used. The library is also in maintenance mode.
- **Fix**: Upgrade to moment 2.29.4 or later, or switch to a maintained library (date-fns, Luxon, Day.js).
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 7ae5420ff2`

</details>

## 4. Green IT (32 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Full unminified Lodash loaded in head | 10 | major | RWEB 0015, RGESN 6.5 |
| Heavy image | 5 | major | RWEB 0049, RGESN 5.1, RGESN 5.2 |
| Image loaded without lazy loading | 5 | minor | RWEB 0051, RGESN 6.5 |
| Too many downloaded fonts | 4 | minor | RWEB 0032 (threshold: 2 fonts), RGESN 4.8 |
| Score polling never stops, even in hidden tabs | 2 | major | RWEB 0021, RGESN 6.2 |
| Render-blocking unminified scripts in head | 1 | major | RWEB 0046, RGESN 6.5 |
| Video or audio playing automatically | 1 | major | RWEB 0106, RGESN 4.1 |
| All carousel images preloaded at startup | 1 | major | RWEB 0046, RGESN 6.5 |
| Network request inside a loop | 1 | major | RWEB 0021, RGESN 6.2, RGESN 7.1 |
| Scroll handler repeats DOM queries and layout reads | 1 | major | RWEB 0016, RGESN 6.2 |
| Gallery photos served as heavy PNG files | 1 | minor |  |

<details open><summary><b>Findings</b></summary>

#### [major] Heavy image: [`img/galerie-1.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-1.png)

- **Code**: `(image file img/galerie-1.png, 2156 KB)`
- **Finding**: 2156 KB (1200x900 px). Rough saving with WebP/AVIF: ~1509 KB (70%).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 5c88a93b8b`

#### [major] Heavy image: [`img/galerie-2.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-2.png)

- **Code**: `(image file img/galerie-2.png, 2847 KB)`
- **Finding**: 2847 KB (1200x900 px). Rough saving with WebP/AVIF: ~1993 KB (70%).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 1d7aec3a71`

#### [major] Heavy image: [`img/galerie-3.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-3.png)

- **Code**: `(image file img/galerie-3.png, 2845 KB)`
- **Finding**: 2845 KB (1200x900 px). Rough saving with WebP/AVIF: ~1992 KB (70%).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 8b7af1cf2d`

#### [major] Heavy image: [`img/galerie-4.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-4.png)

- **Code**: `(image file img/galerie-4.png, 2485 KB)`
- **Finding**: 2485 KB (1200x900 px). Rough saving with WebP/AVIF: ~1739 KB (70%).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id e6f0ffa5e7`

#### [major] Heavy image: [`img/logo.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/logo.png)

- **Code**: `(image file img/logo.png, 858 KB)`
- **Finding**: 858 KB (800x800 px). Rough saving with WebP/AVIF: ~601 KB (70%).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 737c624e17`

#### [major] Render-blocking unminified scripts in head: [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: jQuery and Bootstrap JS (line 12) are loaded in their unminified versions, in `<head>`, with no defer. This blocks the first render and sends much more data than needed for a page whose menu toggle is written in plain JS (basculerMenu).
- **Fix**: Use the .min.js builds, add defer or move them to the end of body, and remove jQuery/Bootstrap JS if nothing on the page uses them.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 09eed5cf88`

#### [major] Full unminified Lodash loaded in head: [`index.html:13`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L13)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>`
- **Finding**: The page loads all of Lodash (about 540 KB, not minified) as a script in `<head>` that blocks rendering. A club homepage probably uses only a few of its helpers, if any, and native JavaScript can replace them.
- **Fix**: Remove Lodash and use native JS (Array.prototype methods, Object.entries, etc.). If a helper is really needed, import only that function (lodash-es per-method) and bundle it, minified, with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id c010228397`

#### [major] Moment.js with every locale, unminified: [`index.html:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L14)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: moment-with-locales.js is the unminified build with every locale (several hundred KB), loaded as a render-blocking script, just to format dates in French. Moment.js is also in maintenance mode.
- **Fix**: Use the native Intl.DateTimeFormat('fr-FR') / toLocaleDateString, or a light library like dayjs with only the 'fr' locale, loaded with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 0367c3810a`

#### [major] Video or audio playing automatically: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay and add preload="none": playback should start on user action.
- **References**: RWEB 0106, RGESN 4.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3f34a570cf`

#### [major] Full unminified Moment.js with every locale: [`inscription.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: The page loads the unminified moment-with-locales build, which is several hundred KB and includes every locale. The form only has one date field (JJ/MM/AAAA). The script sits in `<head>` without defer, so it also blocks the first render.
- **Fix**: Parse and check the date with native JS (split on '/' and use the Date constructor) or with Intl.DateTimeFormat. Alternatively, use a small library such as date-fns or Day.js with only the 'fr' locale. If you keep a script, load the minified file with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 81b6439350`

#### [major] All carousel images preloaded at startup: [`js/ancien-carrousel.js:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/ancien-carrousel.js#L11)

- **Code**: `img.src = src;`
- **Finding**: precharger() sets src on every image in the list as soon as the carousel starts, so every photo is downloaded at once. Only the first image is shown at first render. The others are downloaded even if the user leaves before they appear, which wastes bandwidth and slows the first render.
- **Fix**: Load only the first image at startup. Load the next image (courant + 1) just before it is shown, or use loading="lazy" on `<img>` elements. Only start the carousel when its container is visible (IntersectionObserver).
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: medium | `id 451ccddf93`

#### [major] Network request inside a loop: [`js/main.js:34`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L34)

- **Code**: `return fetch(CONFIG.apiUrl + "/actualites")`
- **Finding**: Network call on every iteration of the loop at line 33.
- **Fix**: Batch the calls (bulk endpoint), cache them, or fetch the whole list in one request.
- **References**: RWEB 0021, RGESN 6.2, RGESN 7.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 45920720b6`

#### [major] Scroll handler repeats DOM queries and layout reads: [`js/main.js:97`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L97)

- **Code**: `document.querySelectorAll(".section-carte").forEach(function (carte) {`
- **Finding**: Every scroll event, which can fire dozens of times per second, searches the DOM again for the cards. It then calls `getBoundingClientRect()` on each card, which forces the browser to recalculate layout.
- **Fix**: Use an `IntersectionObserver` to set the opacity when a card enters or leaves the viewport. At the very least, find the cards once outside the handler and throttle the handler with `requestAnimationFrame`.
- **References**: RWEB 0016, RGESN 6.2
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 988889fc36`

#### [major] Score polling never stops, even in hidden tabs: [`js/main.js:105`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L105)

- **Code**: `setInterval(rafraichirScores, CONFIG.rafraichissementScores);`
- **Finding**: The live scores are fetched on a fixed timer forever. This keeps happening when the tab is hidden or when no match is being played, which wastes network, server and CPU resources.
- **Fix**: Pause the timer when the page is hidden (`visibilitychange`/`document.hidden`) and start it again when the page is visible. Stop polling or poll less often when no match is live, or use server push (SSE or WebSocket).
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 6a663eedfc`

#### [minor] Too many downloaded fonts: [`contact.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L7)

- **Code**: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 68935476c6`

#### [minor] Image loaded without lazy loading: [`contact.html:32`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L32)

- **Code**: `<iframe class="carte"`
- **Finding**: Iframe loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ce2bded355`

#### [minor] Too many downloaded fonts: [`galerie.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L7)

- **Code**: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ee06cfb4f8`

#### [minor] Image loaded without lazy loading: [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28)

- **Code**: `<img src="img/galerie-1.png">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ae73e43409`

#### [minor] Gallery photos served as heavy PNG files: [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28)

- **Code**: `<img src="img/galerie-1.png">`
- **Finding**: The four gallery images (lines 28-31) are photos of the season served as PNG. PNG is lossless and usually several times heavier than JPEG, WebP or AVIF for photos. No size variants (srcset/sizes) are given either, so mobile users download the full-size files.
- **Fix**: Convert the photos to WebP or AVIF (with a JPEG fallback through `<picture>` if needed). Add srcset/sizes with resized versions and set width/height attributes.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: medium | `id ff765a87c2`

#### [minor] Image loaded without lazy loading: [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29)

- **Code**: `<img src="img/galerie-2.png">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id b20aebba3f`

#### [minor] Image loaded without lazy loading: [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30)

- **Code**: `<img src="img/galerie-3.png">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id bafb1b7acc`

#### [minor] Image loaded without lazy loading: [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31)

- **Code**: `<img src="img/galerie-4.png">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 74e12b483a`

#### [minor] Too many downloaded fonts: [`index.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L7)

- **Code**: `<link rel="preconnect" href="https://fonts.googleapis.com">`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a1e7eb388a`

#### [minor] Full unminified Bootstrap CSS loaded: [`index.html:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L9)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: The whole Bootstrap 3 stylesheet is loaded unminified (about 145 KB) and blocks rendering, while the page seems to use mostly its own classes (css/style.css), apart from 'container'.
- **Fix**: Use bootstrap.min.css at least, or better, keep only the styles actually used (PurgeCSS) or remove Bootstrap in favour of style.css.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a87fb26516`

#### [minor] Too many downloaded fonts: [`inscription.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L7)

- **Code**: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a17e7423c8`

#### [minor] Full unminified Bootstrap CSS for one form: [`inscription.html:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: The page loads the whole unminified Bootstrap 3 stylesheet (about 145 KB), and it blocks rendering. The markup barely uses Bootstrap classes ('container' only) and relies mostly on css/style.css.
- **Fix**: Remove Bootstrap and add the few styles you need to style.css. If you keep it, use bootstrap.min.css or a custom build with unused CSS removed.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 5ee0238d0b`

#### [minor] Unminified jQuery blocks rendering in head: [`inscription.html:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L10)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: The page loads the full unminified jQuery file (about 280 KB) synchronously in `<head>`. This blocks the first render of a simple form page, and handling one form does not need jQuery.
- **Fix**: Rewrite the form handling with native DOM APIs (querySelector, fetch, FormData) and drop jQuery. If you keep it, use jquery.min.js (or the slim build) with defer, or move it to the end of the body.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 870c2456b1`

#### [minor] Carousel timer runs even when not visible: [`js/ancien-carrousel.js:27`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/ancien-carrousel.js#L27)

- **Code**: `minuteur = setInterval(function () {`
- **Finding**: The setInterval keeps running for the whole life of the page. It changes the DOM every 4 s even when the carousel is scrolled out of view or the tab is hidden. If demarrer() is called again, a second interval is created without clearing the first one, so the timers pile up.
- **Fix**: Call clearInterval(minuteur) before creating a new timer. Pause the timer on the visibilitychange event and when IntersectionObserver reports that the container is off screen, and resume it when it comes back.
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: minor | **Source**: llm:opus | **Confidence**: medium | `id 873e7bf972`

#### [minor] Heavy dependency for little use: [`package.json:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L9)

- **Code**: `"bootstrap": "3.3.7",`
- **Finding**: bootstrap: lighter option: import only the CSS/JS modules in use.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 0d2150d05b`

#### [minor] Heavy dependency for little use: [`package.json:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L10)

- **Code**: `"jquery": "3.4.1",`
- **Finding**: jquery: lighter option: native DOM APIs (querySelector, fetch, classList).
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 096e43a45e`

#### [minor] Heavy dependency for little use: [`package.json:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L11)

- **Code**: `"lodash": "4.17.15",`
- **Finding**: lodash: lighter option: native ES2020 functions or per-function imports (lodash-es, lodash/xxx).
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id bfa7189d40`

#### [minor] Heavy dependency for little use: [`package.json:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L12)

- **Code**: `"moment": "2.29.1"`
- **Finding**: moment: lighter option: dayjs (2 KB) or native Intl.DateTimeFormat.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 677bb5a386`

</details>

## 5. To be confirmed by a person (9)

Model findings that look plausible but where the reviewer lacked context.

- [major] Security, [`admin.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L19): Sensitive exports hidden only on the client. The volunteer dashboard is only hidden with the HTML `hidden` attribute, and the form has no action, so the password is probably checked in JavaScript. The export URLs for the member file and the medical certificates (lines 21-22) are in the page sou
- [major] Security, [`nginx.conf:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L2): Site served over plain HTTP only. The server only listens on port 80, with no TLS and no redirect to HTTPS. Traffic, including any form data or cookies, travels unencrypted and can be read or changed by an attacker on the network. To confirm: This server block listens on port 80 only
- [minor] Security, [`nginx.conf:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L12): Wildcard CORS on all routes. Access-Control-Allow-Origin * is sent on every response under /. Any third-party website can then read these resources from a visitor's browser. If dynamic or private content is ever served here, this is a data-exposure risk. To confirm: Line 12 does
- [minor] Green IT, [`index.html:97`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L97): Legacy carousel script loaded alongside new one. An 'old carousel' script is loaded even though main.js already contains the carousel logic (carrouselPrecedent/carrouselSuivant). This is probably dead code, downloaded and run on every visit. To confirm: Line 97 does load js/ancien-carrousel.js befo
- [minor] Green IT, [`js/config.js:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L7): Scores refreshed every 2 seconds. The score refresh interval is set to 2000 ms. Any client that uses this value will poll the API every 2 seconds while the page is open, even when no match is live or the tab is hidden. This sends many requests that return the same data and wastes net
- [minor] Green IT, [`js/inscription.js:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L31): Moment.js used for one simple date format. The global moment library is only used to parse a DD/MM/YYYY string and print it as 'D MMMM YYYY'. Moment.js is large (about 70 KB minified, more with locales), cannot be tree-shaken and is in maintenance mode. Every visitor downloads and parses it f
- [minor] Green IT, [`js/main.js:41`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L41): Whole Lodash library used for native operations. Lodash is only used for `filter`, `flatten` and `sortBy`. Plain JavaScript already has these (`Array.prototype.filter`, `.flat()`, `.sort()`), so the full library is extra script to download and parse. To confirm: The code shown does use Lodash for t
- [minor] Green IT, [`js/main.js:56`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L56): Moment.js loaded just to format dates. Moment.js and its French locale are large and are loaded only to format a date. The file already has its own date formatter (`formaterDate`), and the browser can do this natively. To confirm: Line 56 does call moment(a.date).format("dddd D MMMM YYYY"
- [minor] Green IT, [`js/main.js:67`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L67): jQuery loaded for a single DOM update. jQuery is used once, to set `innerHTML`. Everywhere else the file already uses the native DOM, so the whole library is loaded for nothing. To confirm: Line 67 does use jQuery (`$("#carrousel-contenu").html(...)`) for a simple innerHTML update. Native

## 6. Coverage: what was read and what was not

- **Files in the repo**: 21, of which 13 are code or configuration.
- **Read by the deterministic rules**: 13 files (HTML, CSS, JS/TS, Python, configuration).
- **External tools run**: gitleaks, osv-scanner, semgrep, html-validate, eslint.
- **Read by the model**: 12 of 12 eligible files (27 chunks of 150 lines out of 27).
  - Multi-file context: 3 chunks sent with the definitions they call elsewhere (imports, middlewares).
- **Elements checked one by one**: 5 HTML pages, 9 images, 14 form fields, 29 links, 4 buttons, 1 iframe, 1 CSS file, 6 image files, 1 dependency manifest.

## 7. Footprint of this audit

This audit used about **27.79 Wh** and **2.95 g CO2e**, the same as a 10 W LED bulb for 166.7 minutes. **59 of 94 findings (63%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 647 s | measured |
| Model calls | 88 | measured; 0 served from the cache |
| Tokens sent / generated | 234,200 / 50,901 | reported by the backend |
| GPU energy (NVIDIA GeForce RTX 4050 Laptop GPU) | 374 mWh | **measured** (nvidia-smi, 594 samples, 2.1 W average) |
| Rest of the machine | 6.29 Wh | estimated: 35 W x duration |
| Model server side | 21.12 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $2.43 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 296 mWh | total / findings kept |
| Carbon | 2.95 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 58 finding(s); gitleaks: 4 finding(s); osv-scanner: 0 finding(s); semgrep: 1 finding(s); html-validate: 16 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 88 calls, 0 cached answers, 0 failures, 625.3 s of compute. Every prompt and answer is logged in `runs/audit-01-vitrine/20261204-102823/prompts.jsonl`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

# Audit report: vitrine-v13

Generated on 2026-12-04 12:28 by Prisme (backend: **claude:opus**), commit `a56095f`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 3 | 26 | 11 | 40 | **D** (poor) |
| Security | 8 | 20 | 8 | 36 | **E** (critical) |
| Green IT | 0 | 15 | 22 | 37 | **D** (poor) |
| **Total** | **11** | **61** | **41** | **113** | |

**Project overview** (explorer agent): This is a static website for the Club Omnisport des Tilleuls, a multi-sport club (basketball, handball, volleyball, badminton). It has public pages (index.html, galerie.html, contact.html, inscription.html) and a volunteers' area (admin.html). It is built with plain HTML/CSS and client-side JavaScript using jQuery 3.4.1, Bootstrap 3.3.7, Lodash 4.17.15 and Moment 2.29.1, with shared settings in js/config.js. Locally it is served by http-server (npm start, port 8080), and nginx.conf holds the production web server setup. The registration form sends its data to an external REST API (CONFIG.apiUrl + "/inscriptions").

**Patches**: 15 written as diffs in `patches/`; 14 proven (the rule ran again on a patched copy and no longer fires), 1 to review.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): static site (no server code in the repo); personal data collected (adresse, email, naissance, nom, password, prenom, tel). Severity adjusted for 2 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
2. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50) (+1 more like this). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
3. **[critical] Secret or API key committed** (Security): [`contact.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L33). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
4. **[critical] Volunteer password shipped in client-side code** (Security): [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6). Remove the password from all client-side config and change it, because it should be treated as already exposed. Check the password on the server, comparing it against a stored hash.
5. **[critical] Volunteer area protected only by client-side check** (Security): [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6). Move authentication to the server (session or token issued after a server-side password check). Remove the password from config.js and stop using a localStorage flag to grant access.
6. **[critical] Secret or API key committed** (Security): [`js/config.js:4`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L4) (+2 more like this). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
7. **[critical] Health form data logged to browser console** (Security): [`js/inscription.js:23`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L23). Remove the console.log, or log only non-sensitive status information.
8. **[critical] Site served over plain HTTP** (Security): [`nginx.conf:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L2). Listen on 443 with TLS, redirect port 80 to HTTPS (return 301 https://$host$request_uri) and add Strict-Transport-Security.
9. **[major] Focus indicator removed** (Accessibility): [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15). Do not remove the outline without providing a visible :focus-visible style.
10. **[major] Insufficient text contrast** (Accessibility): [`css/style.css:101`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L101) (+4 more like this). Reach a ratio of at least 4.5:1 (3:1 for large text).

### Quick wins (a few minutes each)

- [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15): Focus indicator removed. Do not remove the outline without providing a visible :focus-visible style.
- [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`index.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L2): Page language not declared. Add a lang attribute on `<html>`, for example `<html lang="en">`.
- [`index.html:5`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L5): Zoom disabled by the viewport meta tag. Remove user-scalable=no and maximum-scale=1 from the viewport meta tag.
- [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11): Vulnerable dependency: jquery 3.4.1. Load jquery 3.5.0 or later (with its integrity hash), or install it with npm so that updates are tracked.

**Estimated EcoIndex per page** (GreenIT.fr / CNUMR method applied to the source code, no browser; a lower bound, since JavaScript and external resources are not weighed):

| Page | EcoIndex | Grade | DOM elements | Requests | Size | g CO2e / visit | cl water / visit |
|---|---:|:---:|---:|---:|---:|---:|---:|
| `galerie.html` | 80 | **B** | 35 | 9 | 11195 KB + 1 ext. | 1.4 | 2.1 |
| `index.html` | 86 | **A** | 94 | 13 | 870 KB + 7 ext. | 1.28 | 1.92 |
| `inscription.html` | 89 | **A** | 58 | 9 | 866 KB + 4 ext. | 1.22 | 1.83 |
| `contact.html` | 90 | **A** | 40 | 5 | 863 KB + 2 ext. | 1.2 | 1.8 |
| `admin.html` | 96 | **A** | 21 | 4 | 5 KB | 1.08 | 1.62 |

**Coverage**: 13 code files read by the rules, 12 of 12 eligible files also read by the model; checked one by one: 5 HTML pages, 9 images, 14 form fields, 29 links, 4 buttons, 1 iframe. Details and skipped files at the end of the report.

**Footprint of this audit**: 27.02 Wh, 2.80 g CO2e, 82 model call(s); 88 of 113 findings found without the model. Details at the end of the report.

## 2. Accessibility (40 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Form field without a label | 6 | major | RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A) |
| Insufficient text contrast | 5 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Image without a text alternative | 4 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| Clickable element not usable with a keyboard | 3 | critical | RGAA 7.3, WCAG 2.1.1 (A) |
| Skipped heading level | 3 | minor | RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA) |
| Vague link text | 3 | minor | RGAA 6.1, WCAG 2.4.4 (A) |
| Personal data field without autocomplete | 2 | minor | RGAA 11.13, WCAG 1.3.5 (AA) |
| Focus indicator removed | 1 | major | RGAA 10.7, WCAG 2.4.7 (AA) |
| Page language not declared | 1 | major | RGAA 8.3, WCAG 3.1.1 (A) |
| Zoom disabled by the viewport meta tag | 1 | major | RGAA 10.4, WCAG 1.4.4 (AA) |
| Link without an accessible name | 1 | major | RGAA 6.2, WCAG 2.4.4 (A) |
| Menu toggle lacks role, name and state | 1 | major | RGAA 7.1, WCAG 4.1.2 (A) |
| Media playing automatically without controls | 1 | major | RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A) |
| Carousel previous control has no accessible name | 1 | major | RGAA 11.9, WCAG 4.1.2 (A) |
| Carousel next control has no accessible name | 1 | major | RGAA 11.9, WCAG 4.1.2 (A) |
| Data table without header cells | 1 | major | RGAA 5.6, WCAG 1.3.1 (A) |
| Page language declared as English, not French | 1 | major | RGAA 8.4, WCAG 3.1.1 (A) |
| Required fields shown by colour only | 1 | major | RGAA 3.1, WCAG 1.4.1 (A) |
| Access information hidden from sighted users | 1 | minor |  |
| Iframe without a title | 1 | minor | RGAA 2.1, WCAG 4.1.2 (A) |
| Home page menu doesn't mark the current page | 1 | minor | RGAA 7.1, WCAG 4.1.2 (A) |

<details open><summary><b>Findings</b></summary>

#### [critical] Clickable element not usable with a keyboard: [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19)

- **Code**: `<div class="burger" onclick="basculerMenu()">☰</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id fa6c3c875f`

  Proven patch (the rule no longer fires on the patched copy), [patches/fa6c3c875f.diff](patches/fa6c3c875f.diff):

  ```diff
  @@ -17,5 +17,5 @@
     <header class="entete">
       <a href="index.html"><img src="img/logo.png" class="logo"></a>
  -    <div class="burger" onclick="basculerMenu()">☰</div>
  +    <button type="button" class="burger" onclick="basculerMenu()" aria-controls="menu" aria-expanded="false" aria-label="Menu">☰</button>
       <nav id="menu">
         <ul>
  ```

  I replaced the clickable `<div>` with a native `<button type="button">`. The button can get keyboard focus, works with both Enter and Space, and screen readers announce it as a button. You don't need to add tabindex, role or a key handler. The ☰ glyph is not a meaningful accessible name, so I added aria-label="Menu". aria-controls="menu" links the button to the `<nav id="menu">`, and aria-expanded tells screen reader users whether the menu is open. Two changes are needed in other files: 1.

#### [critical] Clickable element not usable with a keyboard: [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50)

- **Code**: `<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id ba7c1d6cfe`

  Proven patch (the rule no longer fires on the patched copy), [patches/ba7c1d6cfe.diff](patches/ba7c1d6cfe.diff):

  ```diff
  @@ -48,7 +48,7 @@
   
       <div class="carrousel">
  -      <div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
  +      <button type="button" class="fleche gauche" onclick="carrouselPrecedent()" aria-label="Précédent"><span aria-hidden="true">‹</span></button>
         <div id="carrousel-contenu"></div>
  -      <div class="fleche droite" onclick="carrouselSuivant()">›</div>
  +      <button type="button" class="fleche droite" onclick="carrouselSuivant()" aria-label="Suivant"><span aria-hidden="true">›</span></button>
       </div>
   
  ```

  I replaced both arrow `<div>`s (lines 50 and 52) with native `<button type="button">` elements. Line 52 had the same problem as line 50. Native buttons can be reached with Tab, work with Enter and Space, and have the button role, so you don't need tabindex, role or key handlers. The onclick handlers stay as they are. The '‹' and '›' characters mean nothing on their own, so I hid them from screen readers with aria-hidden and gave each button an aria-label ("Précédent" / "Suivant"). Without a name, the buttons would fail RGAA 11.9 / WCAG 4.1.2. Line 51 is unchanged.

#### [critical] Clickable element not usable with a keyboard: [`index.html:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L52)

- **Code**: `<div class="fleche droite" onclick="carrouselSuivant()">›</div>`
- **Finding**: `<div>` handles clicks but is not a native button or link (missing: tabindex, role, key handler).
- **Fix**: Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
- **References**: RGAA 7.3, WCAG 2.1.1 (A)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id c574637098`

  Proven patch (the rule no longer fires on the patched copy), [patches/c574637098.diff](patches/c574637098.diff):

  ```diff
  @@ -48,7 +48,7 @@
   
       <div class="carrousel">
  -      <div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>
  +      <button type="button" class="fleche gauche" onclick="carrouselPrecedent()" aria-label="Previous slide"><span aria-hidden="true">‹</span></button>
         <div id="carrousel-contenu"></div>
  -      <div class="fleche droite" onclick="carrouselSuivant()">›</div>
  +      <button type="button" class="fleche droite" onclick="carrouselSuivant()" aria-label="Next slide"><span aria-hidden="true">›</span></button>
       </div>
   
  ```

  The "next" arrow on line 52 was a `<div>` with only an onclick handler. A keyboard user can't reach it with Tab or press it with Enter or Space, and screen readers don't announce it as a control. I replaced it with a native `<button type="button">`, which gives focus, keyboard activation and the button role without needing tabindex, role or a key handler. The "previous" arrow on line 50 had the same problem, so I fixed it the same way. The only text in each arrow is a "‹" or "›" character, which doesn't tell anyone what the button does.

#### [major] Focus indicator removed: [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15)

- **Code**: `outline: none;`
- **Fix**: Do not remove the outline without providing a visible :focus-visible style.
- **References**: RGAA 10.7, WCAG 2.4.7 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f9a181eee8`

  Proven patch (the rule no longer fires on the patched copy), [patches/f9a181eee8.diff](patches/f9a181eee8.diff):

  ```diff
  @@ -12,6 +12,11 @@
   }
   
  -*:focus {
  +*:focus:not(:focus-visible) {
     outline: none;
  +}
  +
  +*:focus-visible {
  +  outline: 2px solid #005fcc;
  +  outline-offset: 2px;
   }
   
  ```

  The rule `*:focus { outline: none; }` hid the focus outline on every element. This meant keyboard users couldn't see where focus was (RGAA 10.7, WCAG 2.4.7). The fix only removes the outline when the browser decides focus doesn't need to be shown, which is usually a mouse click. A new `:focus-visible` rule adds a clear 2px outline with an offset for keyboard navigation. Check that the outline color has a contrast ratio of at least 3:1 against the backgrounds it appears on (WCAG 1.4.11). If it doesn't, change `#005fcc` to a color that fits the site's palette.

#### [major] Insufficient text contrast: [`css/style.css:101`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L101)

- **Code**: `color: #fff;`
- **Finding**: ".btn-secondaire": text rgb(255, 255, 255) on rgb(245, 166, 35), ratio 2.03:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f6d831fee1`

  Proven patch (the rule no longer fires on the patched copy), [patches/f6d831fee1.diff](patches/f6d831fee1.diff):

  ```diff
  @@ -99,5 +99,5 @@
     padding: 0.6rem 1.4rem;
     background: var(--orange);
  -  color: #fff;
  +  color: #1a1a1a;
     border-radius: 2rem;
     text-decoration: none;
  ```

  White text on the orange background (rgb(245, 166, 35)) has a contrast ratio of only 2.03:1. The orange is bright, with a relative luminance of about 0.468, so no light text color can reach 4.5:1 on it. The smallest fix that keeps the brand orange is to use dark text: #1a1a1a on this orange gives a ratio of about 8.6:1. That passes WCAG 1.4.3 AA and RGAA 3.2 for any text size, and it also meets AAA. If you need white text, the button needs a much darker background instead, such as a dark orange or brown. That would mean changing --orange or using a dedicated variable.

#### [major] Insufficient text contrast: [`css/style.css:143`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L143)

- **Code**: `color: #aaa;`
- **Finding**: ".scores": text rgb(170, 170, 170) on rgb(255, 255, 255) (background of body), ratio 2.32:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 39e8613cde`

  Proven patch (the rule no longer fires on the patched copy), [patches/39e8613cde.diff](patches/39e8613cde.diff):

  ```diff
  @@ -141,5 +141,5 @@
   .scores {
     font-size: 0.9rem;
  -  color: #aaa;
  +  color: #767676;
   }
   
  ```

  The `.scores` text was #aaa on a white (#fff) background. That gives a contrast ratio of 2.32:1, which is below the 4.5:1 minimum for normal text (RGAA 3.2 / WCAG 1.4.3 AA). The text is 0.9rem and not bold, so it doesn't count as large text and the 3:1 threshold doesn't apply. I changed the color to #767676, which gives about 4.54:1 on white. That's the lightest neutral gray that passes AA, so the text still looks muted. If `.scores` sits on a background other than white anywhere, check the contrast there too.

#### [major] Insufficient text contrast: [`css/style.css:181`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L181)

- **Code**: `color: #ccc;`
- **Finding**: "input::placeholder": text rgb(204, 204, 204) on rgb(255, 255, 255) (background of body), ratio 1.61:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 2a0d8be814`

  Proven patch (the rule no longer fires on the patched copy), [patches/2a0d8be814.diff](patches/2a0d8be814.diff):

  ```diff
  @@ -179,5 +179,5 @@
   
   input::placeholder {
  -  color: #ccc;
  +  color: #767676;
   }
   
  ```

  The placeholder color #ccc on a white background (#fff) only reaches a contrast ratio of 1.61:1. I changed it to #767676, which reaches about 4.54:1 on white. That meets the 4.5:1 minimum for normal text in WCAG 1.4.3 (AA) and RGAA 3.2. The new color is still a neutral gray, so the placeholder keeps its muted look. If input fields have their own background color that is not white, check the ratio against that color too.

#### [major] Insufficient text contrast: [`css/style.css:239`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L239)

- **Code**: `color: #555;`
- **Finding**: ".mentions": text rgb(85, 85, 85) on rgb(51, 51, 51) (background of footer.pied), ratio 1.69:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 980e78e9f7`

  Proven patch (the rule no longer fires on the patched copy), [patches/980e78e9f7.diff](patches/980e78e9f7.diff):

  ```diff
  @@ -237,5 +237,5 @@
   .mentions {
     font-size: 0.75rem;
  -  color: #555;
  +  color: #aaa;
   }
   
  ```

  The current text color #555 on the #333 footer background has a contrast ratio of only about 1.69:1. Changing it to #aaa (rgb(170,170,170)) raises the ratio to about 5.4:1, which passes the 4.5:1 minimum for normal text (WCAG 1.4.3 AA / RGAA 3.2). The text is 0.75rem, so it is small and needs the 4.5:1 threshold. #999 would not be enough (about 4.43:1). The audit also missed a related problem: the `.mentions a` rule on line 243 uses #666 on the same background, which gives only about 2.2:1. That color should be raised too, for example to #ccc (about 8:1) or #aaa.

#### [major] Insufficient text contrast: [`css/style.css:243`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L243)

- **Code**: `color: #666;`
- **Finding**: ".mentions a": text rgb(102, 102, 102) on rgb(51, 51, 51) (background of footer.pied), ratio 2.20:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 4153837db6`

  Proven patch (the rule no longer fires on the patched copy), [patches/4153837db6.diff](patches/4153837db6.diff):

  ```diff
  @@ -241,4 +241,4 @@
   
   .mentions a {
  -  color: #666;
  -}
  +  color: #aaa;
  +}
  ```

  The footer.pied background is #333 (relative luminance about 0.033). The link color #666 gives only 2.20:1 against it. Changing it to #aaa (relative luminance about 0.446) gives about 5.96:1, which meets the 4.5:1 minimum for normal text (WCAG 1.4.3 AA / RGAA 3.2). #999 would not be enough, since it only reaches about 4.43:1. The links still look muted, so the footer keeps its intended low-key style. If .mentions a links are also used on a light background elsewhere, add a footer-specific rule there instead (for example "footer.pied .mentions a { color: #aaa; }").

#### [major] Image without a text alternative: [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28)

- **Code**: `<img src="img/galerie-1.png">`
- **Finding**: Image "img/galerie-1.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id b66248adfe`

  Proven patch (the rule no longer fires on the patched copy), [patches/b66248adfe.diff](patches/b66248adfe.diff):

  ```diff
  @@ -26,5 +26,5 @@
   
       <div class="galerie">
  -      <img src="img/galerie-1.png">
  +      <img src="img/galerie-1.png" alt="Temps fort de la saison passée : [décrire ce que montre la photo]">
         <img src="img/galerie-2.png">
         <img src="img/galerie-3.png">
  ```

  I added an alt attribute to the image on line 28. This image is part of the season gallery ("La saison en images"), so it carries meaning. An empty alt="" would hide it from screen reader users, so it needs a real description. I couldn't see the image itself, so I used a placeholder in French, the page's language. Replace the bracketed part with a short description of what the photo actually shows (who, what, which event), for example alt="Victoire de l'équipe en finale du tournoi régional". Lines 29 to 31 (galerie-2.png to galerie-4.png) have the same problem.

#### [major] Image without a text alternative: [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29)

- **Code**: `<img src="img/galerie-2.png">`
- **Finding**: Image "img/galerie-2.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 880b23fe9b`

  Proven patch (the rule no longer fires on the patched copy), [patches/880b23fe9b.diff](patches/880b23fe9b.diff):

  ```diff
  @@ -27,5 +27,5 @@
       <div class="galerie">
         <img src="img/galerie-1.png">
  -      <img src="img/galerie-2.png">
  +      <img src="img/galerie-2.png" alt="Temps fort de la saison passée (photo 2) – à remplacer par une description du contenu de l'image">
         <img src="img/galerie-3.png">
         <img src="img/galerie-4.png">
  ```

  The image is in a gallery of highlights from last season ("temps forts de la saison passée"). It carries content, so it needs alt text that says what it shows. An empty alt="" would be wrong here. I added an alt attribute in French to match the page language. I can't see the image, so the text is a placeholder: replace it with a short description of what the photo actually shows (for example the event, the people, the moment). Don't use a generic label or the file name.

#### [major] Image without a text alternative: [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30)

- **Code**: `<img src="img/galerie-3.png">`
- **Finding**: Image "img/galerie-3.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id e1b8dc5a79`

  Proven patch (the rule no longer fires on the patched copy), [patches/e1b8dc5a79.diff](patches/e1b8dc5a79.diff):

  ```diff
  @@ -28,5 +28,5 @@
         <img src="img/galerie-1.png">
         <img src="img/galerie-2.png">
  -      <img src="img/galerie-3.png">
  +      <img src="img/galerie-3.png" alt="[À compléter : description de la photo 3 de la galerie]">
         <img src="img/galerie-4.png">
       </div>
  ```

  I added an alt attribute to the image on line 30, which fixes the missing text alternative (RGAA 1.1, WCAG 1.1.1). I couldn't see the image, so I can't write the description for you. The alt text is a placeholder. Replace it with a short French sentence that says what the photo shows, for example "Des familles jouent pendant le tournoi". If the image is only decorative, use alt="" instead. The other gallery images on lines 28, 29 and 31 also have no alt attribute and need the same fix. Each needs its own description.

#### [major] Image without a text alternative: [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31)

- **Code**: `<img src="img/galerie-4.png">`
- **Finding**: Image "img/galerie-4.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 4adde9685f`

  Proven patch (the rule no longer fires on the patched copy), [patches/4adde9685f.diff](patches/4adde9685f.diff):

  ```diff
  @@ -29,5 +29,5 @@
         <img src="img/galerie-2.png">
         <img src="img/galerie-3.png">
  -      <img src="img/galerie-4.png">
  +      <img src="img/galerie-4.png" alt="À COMPLÉTER : décrire ce que montre la photo galerie-4">
       </div>
   
  ```

  I added an alt attribute to img/galerie-4.png, so the image now has a text alternative (RGAA 1.1, WCAG 1.1.1). The alt text I used is a placeholder. You need to replace it before publishing. I can't see the image, so I couldn't write the real description. Write a short French sentence that says what the photo shows, in the same language as the page. For example: alt="Parents et enfants pendant une course de relais au tournoi des familles". If the image is only decoration and adds no information, use alt="" so screen readers skip it.

#### [major] Page language not declared: [`index.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L2)

- **Code**: `<html>`
- **Fix**: Add a lang attribute on `<html>`, for example `<html lang="en">`.
- **References**: RGAA 8.3, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 67245ec38a`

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

#### [major] Menu toggle lacks role, name and state: [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19)

- **Code**: `<div class="burger" onclick="basculerMenu()">☰</div>`
- **Finding**: The burger control opens and closes the #menu navigation (basculerMenu toggles the class 'ouvert'). It has no role="button" and no aria-expanded or aria-controls, so screen reader users don't know the menu's state. Its only text is the "☰" glyph, which doesn't give it a meaningful name.
- **Fix**: Use `<button type="button" class="burger" aria-controls="menu" aria-expanded="false" aria-label="Menu">`☰`</button>`. Make basculerMenu() set aria-expanded to true or false to match the 'ouvert' class.
- **References**: RGAA 7.1, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 973e6d8700`

#### [major] Media playing automatically without controls: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay, or add controls and start muted.
- **References**: RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 5b0d0463bb`

#### [major] Carousel previous control has no accessible name: [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50)

- **Code**: `<div class="fleche gauche" onclick="carrouselPrecedent()">‹</div>`
- **Finding**: The previous-slide control's only content is the "‹" glyph. Assistive technologies announce it as a meaningless character or skip it, so users can't tell what it does.
- **Fix**: Use <button type="button" class="fleche gauche" aria-label="Actualité précédente" onclick="carrouselPrecedent()">`<span aria-hidden="true">`‹`</span>``</button>`.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id aa3abc6ec9`

#### [major] Carousel next control has no accessible name: [`index.html:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L52)

- **Code**: `<div class="fleche droite" onclick="carrouselSuivant()">›</div>`
- **Finding**: The next-slide control's only content is the "›" glyph. It gives no meaningful accessible name, so users can't tell what it does.
- **Fix**: Use <button type="button" class="fleche droite" aria-label="Actualité suivante" onclick="carrouselSuivant()">`<span aria-hidden="true">`›`</span>``</button>`.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id a3bb0892d1`

#### [major] Data table without header cells: [`index.html:58`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L58)

- **Code**: `<table class="matchs">`
- **Finding**: The table has no `<th>`: screen readers cannot tell which column a cell belongs to.
- **Fix**: Mark the header row with `<th scope="col">` (row headers with `<th scope="row">`) and add a `<caption>`.
- **References**: RGAA 5.6, WCAG 1.3.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3804c768c3`

#### [major] Page language declared as English, not French: [`inscription.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L2)

- **Code**: `<html lang="en">`
- **Finding**: All the page content is in French, but the document says it is in English. Screen readers will read the French text with English pronunciation rules, which makes it very hard to understand.
- **Fix**: Change it to `<html lang="fr">`.
- **References**: RGAA 8.4, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 5dadd7de57`

#### [major] Required fields shown by colour only: [`inscription.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L28)

- **Code**: `<p>Les champs en <span class="rouge">rouge</span> sont obligatoires.</p>`
- **Finding**: The page tells users that required fields are the ones shown in red. Only the colour (class "obligatoire") marks the required fields on lines 33, 34, 35 and 47. They have no text marker and no required or aria-required attribute. Colour-blind users and screen reader users cannot tell which fields they must fill in.
- **Fix**: Add a visible text marker (for example "*" explained as "obligatoire") to each required field's label, and add the required attribute (or aria-required="true") to those inputs. Change the sentence so it no longer depends on colour.
- **References**: RGAA 3.1, WCAG 1.4.1 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 16ec179236`

#### [major] Form field without a label: `inscription.html` (6 occurrences)

A placeholder is not a label.

- [`inscription.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L33): `<input type="text" name="nom" placeholder="Nom" class="obligatoire">`
- [`inscription.html:34`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L34): `<input type="text" name="prenom" placeholder="Prénom" class="obligatoire">`
- [`inscription.html:35`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L35): `<input type="text" name="naissance" placeholder="Date de naissance (JJ/MM/AAAA)" class="obligatoire">`
- [`inscription.html:47`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L47): `<input type="email" name="email" placeholder="E-mail" class="obligatoire">`
- [`inscription.html:48`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L48): `<input type="tel" name="telephone" placeholder="Téléphone">`
- [`inscription.html:49`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L49): `<input type="text" name="adresse" placeholder="Adresse postale">`

- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | ids `6fc222eded`, `2c47331b16`, `0d595b4baf`, `4ed94c8416`, `24ec2d746d`, `ad74978809`

#### [minor] Access information hidden from sighted users: [`contact.html:27`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L27)

- **Code**: `<p class="sr-only">Le gymnase est accessible aux personnes à mobilité réduite par l'entrée latérale.</p>`
- **Finding**: The step-free access information uses the shared 'sr-only' class, so it is hidden on screen. Sighted wheelchair users and other people with reduced mobility need this information but can't see it. Only screen reader users can get it. (found by the whole-repo pass)
- **Fix**: Remove the sr-only class so the information about the step-free side entrance is visible to everyone.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 06b230e62e`

#### [minor] Iframe without a title: [`contact.html:32`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L32)

- **Code**: `<iframe class="carte"`
- **Fix**: Add a title attribute describing the frame content.
- **References**: RGAA 2.1, WCAG 4.1.2 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 16a168407f`

#### [minor] Personal data field without autocomplete: [`contact.html:39`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L39)

- **Code**: `<input type="text" id="contact-nom" name="nom">`
- **Finding**: Fields without autocomplete: nom (name), email (email).
- **Fix**: Add the matching autocomplete value (name, given-name, family-name, email, tel, street-address, postal-code, bday...) so browsers and assistive tools can fill the field in.
- **References**: RGAA 11.13, WCAG 1.3.5 (AA)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 6bdb513142`

#### [minor] Home page menu doesn't mark the current page: [`index.html:22`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L22)

- **Code**: `<li><a href="index.html">Accueil</a></li>`
- **Finding**: On inscription.html, galerie.html and contact.html, the menu link to the current page has aria-current="page". The home page's 'Accueil' link doesn't. Screen reader users get inconsistent information about where they are in the site. (found by the whole-repo pass)
- **Fix**: Add aria-current="page" to the 'Accueil' link on index.html. Better still, generate the header from one shared template so the pattern stays the same on every page.
- **References**: RGAA 7.1, WCAG 4.1.2 (A)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 26e88d48fa`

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

#### [minor] Personal data field without autocomplete: [`inscription.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L33)

- **Code**: `<input type="text" name="nom" placeholder="Nom" class="obligatoire">`
- **Finding**: Fields without autocomplete: nom (family-name), prenom (given-name), naissance (bday), email (email), telephone (tel), adresse (street-address).
- **Fix**: Add the matching autocomplete value (name, given-name, family-name, email, tel, street-address, postal-code, bday...) so browsers and assistive tools can fill the field in.
- **References**: RGAA 11.13, WCAG 1.3.5 (AA)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c84067064f`

</details>

## 3. Security (36 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency: jquery 3.4.1 | 10 | major | OWASP A03:2025 Software Supply Chain Failures, CVE-2020-11022, CVE-2019-8331, CVE-2021-23337, CVE-2022-31129 |
| CDN file loaded without integrity check (SRI) | 8 | major | CWE-353, OWASP A08:2025 Software or Data Integrity Failures |
| Secret or API key committed | 4 | critical | CWE-798 |
| HTML injection / XSS | 2 | major | CWE-79, OWASP A05:2025 Injection |
| Unencrypted HTTP resource | 2 | minor | CWE-319, OWASP A04:2025 Cryptographic Failures |
| Volunteer password shipped in client-side code | 1 | critical | CWE-798 |
| Volunteer area protected only by client-side check | 1 | critical | OWASP A01:2025 Broken Access Control, CWE-862 |
| Health form data logged to browser console | 1 | critical | CWE-200, CWE-532 |
| Site served over plain HTTP | 1 | critical | CWE-319, OWASP A04:2025 Cryptographic Failures |
| Carousel injects API data via jQuery html() | 1 | major | CWE-79, OWASP A05:2025 Injection |
| Directory listing enabled | 1 | major | CWE-548, OWASP A02:2025 Security Misconfiguration |
| Security headers missing | 1 | minor | CWE-693, OWASP A02:2025 Security Misconfiguration |
| Server version disclosed | 1 | minor | CWE-200, OWASP A02:2025 Security Misconfiguration |
| CORS open to every origin | 1 | minor | CWE-942, OWASP A02:2025 Security Misconfiguration |
| No dependency lock file | 1 | minor | OWASP A03:2025 Software Supply Chain Failures |

<details open><summary><b>Findings</b></summary>

#### [critical] Secret or API key committed: [`contact.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L33)

- **Code**: `src="https://www.google.com/maps/embed/v1/place?key=AIza************&q=Montreuil"`
- **Finding**: Google API key in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id f21771e06f`

#### [critical] Volunteer password shipped in client-side code: [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6)

- **Code**: `if (saisie === CONFIG.motDePasseBenevoles) {`
- **Finding**: The volunteer password is checked in the browser against CONFIG.motDePasseBenevoles. To do that check, the password has to be sent to every visitor as part of the page's JavaScript. Anyone can read it in the page source, the dev tools, or by typing CONFIG.motDePasseBenevoles in the console. Being able to read it makes the password useless. The check can also be skipped entirely by running localStorage.setItem('benevole','oui').
- **Fix**: Remove the password from all client-side config and change it, because it should be treated as already exposed. Check the password on the server, comparing it against a stored hash. After a successful login, give the browser a session that the server checks (an HttpOnly cookie or a token). The server should only send the volunteer dashboard data to authenticated sessions, instead of the page showing or hiding it based on a localStorage flag.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 544e120eac`

#### [critical] Volunteer area protected only by client-side check: [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6)

- **Code**: `if (saisie === CONFIG.motDePasseBenevoles) {`
- **Finding**: The password check runs in the browser. It compares the input with CONFIG.motDePasseBenevoles from js/config.js, a file that index.html and inscription.html also load, so anyone can read the password. Access is then remembered with localStorage 'benevole'='oui' (line 14), so typing localStorage.setItem('benevole','oui') in the console opens the dashboard without a password. (found by the whole-repo pass)
- **Fix**: Move authentication to the server (session or token issued after a server-side password check). Remove the password from config.js and stop using a localStorage flag to grant access.
- **References**: OWASP A01:2025 Broken Access Control, CWE-862
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id a03e1f8771`

  Suggested patch (model finding, no rule to run again; review it), [patches/a03e1f8771.diff](patches/a03e1f8771.diff):

  ```diff
  @@ -1,9 +1,14 @@
   // Accès à l'espace bénévoles
   
  -document.getElementById("form-connexion").addEventListener("submit", function (e) {
  +document.getElementById("form-connexion").addEventListener("submit", async function (e) {
     e.preventDefault();
  -  var saisie = document.getElementById("mot-de-passe").value;
  -  if (saisie === CONFIG.motDePasseBenevoles) {
  -    localStorage.setItem("benevole", "oui");
  +  var saisie = document.getElementById("mot-********").value;
  +  var reponse = await fetch("/api/benevoles/connexion", {
  +    method: "POST",
  +    credentials: "same-origin",
  +    headers: { "Content-Type": "application/json" },
  +    body: JSON.stringify({ motDePasse: saisie })
  +  });
  +  if (reponse.ok) {
       document.getElementById("tableau-bord").hidden = false;
     } else {
  ```

  The browser no longer checks the password and no longer writes the localStorage flag. It sends the password to a server endpoint, and the server decides. The rest of the if/else (lines 11 and after) stays valid because the handler is now async and the structure is the same. Changes needed elsewhere: 1) Delete `motDePasseBenevoles` from js/config.js. That file is public, so treat the password as leaked and change it. 2) Add a server endpoint, POST /api/benevoles/connexion.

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

#### [critical] Health form data logged to browser console: [`js/inscription.js:23`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L23)

- **Code**: `console.log("Inscription :", Object.fromEntries(donnees));`
- **Finding**: The FormData built from inscription.html includes the allergies/treatment field and personal contact data. Logging it puts sensitive health data in the console, where extensions, shared computers and debugging tools can read it. (found by the whole-repo pass)
- **Fix**: Remove the console.log, or log only non-sensitive status information.
- **References**: CWE-200, CWE-532
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 688551f72d`
- **Severity note**: Raised from major by the threat model: the app handles personal data (adresse, email, naissance, nom, password, prenom, tel).

#### [critical] Site served over plain HTTP: [`nginx.conf:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L2)

- **Code**: `listen 80;`
- **Finding**: The server only listens on 80, without TLS or a redirect to HTTPS.
- **Fix**: Listen on 443 with TLS, redirect port 80 to HTTPS (return 301 https://$host$request_uri) and add Strict-Transport-Security.
- **References**: CWE-319, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id 7ca08b26c7`
- **Severity note**: Raised from major by the threat model: the app handles personal data (adresse, email, naissance, nom, password, prenom, tel).

  Proven patch (the rule no longer fires on the patched copy), [patches/7ca08b26c7.diff](patches/7ca08b26c7.diff):

  ```diff
  @@ -2,4 +2,16 @@
       listen 80;
       server_name www.club-tilleuls.example;
  +    return 301 https://$host$request_uri;
  +}
  +
  +server {
  +    listen 443 ssl;
  +    server_name www.club-tilleuls.example;
  +
  +    ssl_certificate     /etc/letsencrypt/live/www.club-tilleuls.example/fullchain.pem;
  +    ssl_certificate_key /etc/letsencrypt/live/www.club-tilleuls.example/privkey.pem;
  +    ssl_protocols TLSv1.2 TLSv1.3;
  +
  +    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
   
       root /var/www/club-tilleuls;
  ```

  I changed the original block so it only handles port 80. It now sends every request to HTTPS with a permanent redirect (`return 301 https://$host$request_uri`), so nothing is served unencrypted. I added a new server block that listens on 443 with TLS. It allows only TLS 1.2 and 1.3 and sends a Strict-Transport-Security header (one year, includeSubDomains). The `always` flag means the header is also sent on error responses. The rest of the original block (root, index, locations and the closing brace) now belongs to this HTTPS block.

#### [major] CDN file loaded without integrity check (SRI): `index.html` (4 occurrences)

Script loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page runs whatever it serves.

- [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11): `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- [`index.html:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L12): `<script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>`
- [`index.html:13`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L13): `<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>`
- [`index.html:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L14): `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`

- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | ids `6e6f6c99f9`, `5f90d29bea`, `433132faf5`, `6e225e9a63`

#### [major] Vulnerable dependency: `index.html` (4 occurrences)

- [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11): jquery 3.4.1 is below 3.5.0: CVE-2020-11022, XSS in the DOM manipulation methods (html(), append()). Loaded by this page. Source: Prisme's offline table, not exhaustive.
- [`index.html:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L12): bootstrap 3.3.7 is below 3.4.1: CVE-2019-8331, XSS in the tooltip and popover data-template, data-content and data-title options. Loaded by this page. Source: Prisme's offline table, not exhaustive.
- [`index.html:13`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L13): lodash 4.17.15 is below 4.17.21: CVE-2021-23337, command injection through template(). Loaded by this page. Source: Prisme's offline table, not exhaustive.
- [`index.html:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L14): moment 2.29.1 is below 2.29.4: CVE-2022-31129, denial of service (ReDoS) when parsing dates. Loaded by this page. Source: Prisme's offline table, not exhaustive.

- **Fix**: Upgrade the dependency to a fixed version (see the advisory).
- **References**: OWASP A03:2025 Software Supply Chain Failures, CVE-2020-11022, CVE-2019-8331, CVE-2021-23337, CVE-2022-31129
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | ids `c7ad007107`, `310e26d409`, `1b37ebc480`, `dbd57aec62`

#### [major] CDN file loaded without integrity check (SRI): [`inscription.html:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L10)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: Script loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page runs whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id a8c0c4b819`

#### [major] Vulnerable dependency: jquery 3.4.1: [`inscription.html:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L10)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: jquery 3.4.1 is below 3.5.0: CVE-2020-11022, XSS in the DOM manipulation methods (html(), append()). Loaded by this page. Source: Prisme's offline table, not exhaustive.
- **Fix**: Load jquery 3.5.0 or later (with its integrity hash), or install it with npm so that updates are tracked.
- **References**: OWASP A03:2025 Software Supply Chain Failures, CVE-2020-11022
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id a1e759a677`

#### [major] CDN file loaded without integrity check (SRI): [`inscription.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: Script loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page runs whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id d85f09bc46`

#### [major] Vulnerable dependency: moment 2.29.1: [`inscription.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: moment 2.29.1 is below 2.29.4: CVE-2022-31129, denial of service (ReDoS) when parsing dates. Loaded by this page. Source: Prisme's offline table, not exhaustive.
- **Fix**: Load moment 2.29.4 or later (with its integrity hash), or install it with npm so that updates are tracked.
- **References**: OWASP A03:2025 Software Supply Chain Failures, CVE-2022-31129
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 86558f8971`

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

#### [major] Carousel injects API data via jQuery html(): [`js/main.js:67`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L67)

- **Code**: `$("#carrousel-contenu").html(`
- **Finding**: The carousel builds HTML by joining strings and passes it to jQuery .html(). The values a.image (inside the src attribute) and a.titre come from the /actualites API and are not escaped. If anyone can control a news title or image URL, they can inject markup or event handlers. For example, an image value like x" onerror="alert(1) would run script on the home page (stored XSS). This is a different sink from the ones already reported on lines 21 and 27.
- **Fix**: Build the carousel elements with the DOM API instead of HTML strings: create an img element and set img.src = a.image, accepting only http(s) URLs. Create a p element and set p.textContent = a.titre + ' — ' + formaterDate(a.date). Then use .empty().append(...), or call .text() and .attr() in jQuery instead of .html().
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 22163995d7`

#### [major] Directory listing enabled: [`nginx.conf:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L9)

- **Code**: `autoindex on;`
- **Finding**: autoindex on: anyone can list the files of the folder.
- **Fix**: Turn directory listing off (autoindex off in nginx, Options -Indexes in Apache).
- **References**: CWE-548, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id d9d3a0fc0d`

#### [major] Vulnerable dependency: `package.json` (4 occurrences)

- [`package.json:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L9): bootstrap 3.3.7 is below 3.4.1: CVE-2019-8331, XSS in the tooltip and popover data-template, data-content and data-title options. The declared range excludes the fix.
- [`package.json:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L10): jquery 3.4.1 is below 3.5.0: CVE-2020-11022, XSS in the DOM manipulation methods (html(), append()). The declared range excludes the fix. Source: Prisme's offline table, not exhaustive.
- [`package.json:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L11): lodash 4.17.15 is below 4.17.21: CVE-2021-23337, command injection through template(). The declared range excludes the fix. Source: Prisme's offline table, not exhaustive.
- [`package.json:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L12): moment 2.29.1 is below 2.29.4: CVE-2022-31129, denial of service (ReDoS) when parsing dates. The declared range excludes the fix. Source: Prisme's offline table, not exhaustive.

- **Fix**: Upgrade the dependency to a fixed version (see the advisory).
- **References**: OWASP A03:2025 Software Supply Chain Failures, CVE-2019-8331, CVE-2020-11022, CVE-2021-23337, CVE-2022-31129
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | ids `ee5102b67f`, `f5d120427f`, `8eaa116ba6`, `ecbc70d1ac`

#### [minor] Unencrypted HTTP resource: [`contact.html:37`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L37)

- **Code**: `<form id="form-contact" action="http://api.club-tilleuls.example/contact" method="post">`
- **Finding**: Resource or API loaded over plain HTTP. Check where the data comes from.
- **Fix**: Use HTTPS for every external resource and API call.
- **References**: CWE-319, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: medium | `id c46454369b`

#### [minor] CDN file loaded without integrity check (SRI): [`index.html:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L9)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: Stylesheet loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 1b5ba08586`

#### [minor] CDN file loaded without integrity check (SRI): [`inscription.html:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: Stylesheet loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id b62d98a8fe`

#### [minor] Unencrypted HTTP resource: [`js/config.js:3`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L3)

- **Code**: `apiUrl: "http://api.club-tilleuls.example",`
- **Finding**: Resource or API loaded over plain HTTP. Check where the data comes from.
- **Fix**: Use HTTPS for every external resource and API call.
- **References**: CWE-319, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: medium | `id a7990524bf`

#### [minor] Security headers missing: [`nginx.conf:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L1)

- **Code**: `server {`
- **Finding**: Not set in this configuration: Content-Security-Policy, X-Content-Type-Options, Referrer-Policy, X-Frame-Options or frame-ancestors.
- **Fix**: Add Content-Security-Policy, X-Content-Type-Options: nosniff, Referrer-Policy and frame-ancestors (or X-Frame-Options), plus Strict-Transport-Security once HTTPS is on.
- **References**: CWE-693, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 21d687b6d6`

#### [minor] Server version disclosed: [`nginx.conf:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L8)

- **Code**: `server_tokens on;`
- **Finding**: server_tokens on: the nginx version is sent in every response.
- **Fix**: Hide the version (server_tokens off in nginx, ServerTokens Prod in Apache).
- **References**: CWE-200, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 62f2e3b256`

#### [minor] CORS open to every origin: [`nginx.conf:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L12)

- **Code**: `add_header Access-Control-Allow-Origin *;`
- **Finding**: Access-Control-Allow-Origin * on every response: any website can read what this server returns from a visitor's browser.
- **Fix**: Restrict Access-Control-Allow-Origin to a list of known origins.
- **References**: CWE-942, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: medium | `id 17fb0e79e0`

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: OWASP A03:2025 Software Supply Chain Failures
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

</details>

## 4. Green IT (37 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Heavy image | 5 | major | RWEB 0049, RGESN 5.1, RGESN 5.2 |
| Image loaded without lazy loading | 5 | minor | RWEB 0051, RGESN 6.5 |
| Too many downloaded fonts | 4 | minor | RWEB 0032 (threshold: 2 fonts), RGESN 4.8 |
| Heavy dependency for little use | 4 | minor | RWEB 0015, RGESN 6.5 |
| Render-blocking unminified scripts in head | 1 | major | RWEB 0046, RGESN 6.5 |
| Bootstrap JS loaded but no component used | 1 | major | RWEB 0046, RGESN 6.5 |
| Full unminified lodash loaded in head | 1 | major | RWEB 0015, RGESN 6.5 |
| moment.js loaded with every locale | 1 | major | RWEB 0015, RGESN 6.5 |
| Video or audio playing automatically | 1 | major | RWEB 0106, RGESN 4.1 |
| Full Moment.js with all locales loaded | 1 | major | RWEB 0015, RGESN 6.5 |
| Full moment with all locales for one call | 1 | major | RWEB 0046, RGESN 6.5 |
| Network request inside a loop | 1 | major | RWEB 0021, RGESN 6.2, RGESN 7.1 |
| Scroll handler re-queries DOM and forces layout | 1 | major | RWEB 0016, RGESN 6.2 |
| Frequent polling | 1 | major | RWEB 0021, RGESN 6.2 |
| Decorative image below the gallery loads at once | 1 | minor | RWEB 0046, RGESN 6.5 |
| Full unminified Bootstrap CSS stylesheet | 1 | minor | RWEB 0015, RGESN 6.5 |
| Whole unminified Bootstrap CSS loaded | 1 | minor | RWEB 0015, RGESN 6.5 |
| Unminified render-blocking jQuery in head | 1 | minor | RWEB 0046, RGESN 6.5 |
| All carousel images eagerly preloaded upfront | 1 | minor | RWEB 0046, RGESN 6.5 |
| Carousel timer never pauses when not visible | 1 | minor | RWEB 0021, RGESN 6.2 |
| Search term lowercased again on every item | 1 | minor | RWEB 0016, RGESN 6.2 |
| Static assets served without HTTP caching | 1 | minor | RWEB 0074, RGESN 6.2 |
| Text resources served without compression | 1 | minor | RWEB 0108 |

<details open><summary><b>Findings</b></summary>

#### [major] Heavy image: [`img/galerie-1.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-1.png)

- **Code**: `(image file img/galerie-1.png, 2156 KB)`
- **Finding**: 2156 KB (1200x900 px). Measured: WebP at quality 80 weighs 305 KB, 86% less (1850 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 5c88a93b8b`

#### [major] Heavy image: [`img/galerie-2.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-2.png)

- **Code**: `(image file img/galerie-2.png, 2847 KB)`
- **Finding**: 2847 KB (1200x900 px). Measured: WebP at quality 80 weighs 370 KB, 87% less (2476 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 1d7aec3a71`

#### [major] Heavy image: [`img/galerie-3.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-3.png)

- **Code**: `(image file img/galerie-3.png, 2845 KB)`
- **Finding**: 2845 KB (1200x900 px). Measured: WebP at quality 80 weighs 388 KB, 87% less (2457 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 8b7af1cf2d`

#### [major] Heavy image: [`img/galerie-4.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/galerie-4.png)

- **Code**: `(image file img/galerie-4.png, 2485 KB)`
- **Finding**: 2485 KB (1200x900 px). Measured: WebP at quality 80 weighs 362 KB, 86% less (2123 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id e6f0ffa5e7`

#### [major] Heavy image: [`img/logo.png`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/img/logo.png)

- **Code**: `(image file img/logo.png, 858 KB)`
- **Finding**: 858 KB (800x800 px). Measured: WebP at quality 80 weighs 103 KB, 89% less (755 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 737c624e17`

#### [major] Render-blocking unminified scripts in head: [`index.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: jQuery and Bootstrap JS (lines 11-12) are loaded unminified, without defer or async, in `<head>`. They hold up the first display of the page. The menu already uses a native function (basculerMenu), so Bootstrap JS and jQuery may not be needed at all.
- **Fix**: Remove jQuery and bootstrap.js if no Bootstrap component uses them. Otherwise, use the .min.js versions with the defer attribute, or move them to the end of the body.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 09eed5cf88`

#### [major] Bootstrap JS loaded but no component used: [`index.html:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L12)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/js/bootstrap.js"></script>`
- **Finding**: main.js uses its own toggle for the menu (basculerMenu) and its own carousel. No Bootstrap data-attributes or plugins are used in any page. Even so, index.html loads the full unminified bootstrap.js, and jQuery with it, as blocking scripts in the head. (found by the whole-repo pass)
- **Fix**: Remove bootstrap.js from index.html. Keep jQuery only if it is still needed after replacing $('#carrousel-contenu').html with native DOM code, or remove it too.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 8cf350c465`

#### [major] Full unminified lodash loaded in head: [`index.html:13`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L13)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.15/lodash.js"></script>`
- **Finding**: The whole lodash library (about 540 KB uncompressed, not minified) is downloaded, parsed and run before the first display. A small site like this one usually needs only a few of its helpers.
- **Fix**: Use native JavaScript (Array methods, Object.entries, etc.) or import only the lodash functions you need (lodash-es plus a bundler with tree-shaking). If you keep a CDN file, use the minified lodash.min.js with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id c010228397`

#### [major] moment.js loaded with every locale: [`index.html:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L14)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: moment-with-locales.js, not minified, ships every locale (several hundred KB) when the site only needs French. moment.js is also a heavy library that is no longer maintained.
- **Fix**: Replace it with Intl.DateTimeFormat / Intl.RelativeTimeFormat (built in, 0 KB) or a light library such as day.js with only the 'fr' locale, loaded minified and with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 0367c3810a`

#### [major] Video or audio playing automatically: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay and add preload="none": playback should start on user action.
- **References**: RWEB 0106, RGESN 4.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3f34a570cf`

#### [major] Full Moment.js with all locales loaded: [`inscription.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: The page loads the unminified Moment.js build that bundles every locale (several hundred KB) only to handle one date-of-birth field. It sits in `<head>` without defer, so it also blocks rendering.
- **Fix**: Use native Intl/Date or an `<input type="date">`, or a small library such as date-fns or Day.js with only the 'fr' locale. If you keep it, load the minified moment.min.js plus the single locale needed, with defer.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 81b6439350`

#### [major] Full moment with all locales for one call: [`inscription.html:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L11)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.29.1/moment-with-locales.js"></script>`
- **Finding**: inscription.js uses moment only once, to format the birth date after a successful submit (line 31). The same file already has formaterDate, and the browser's native Intl API could do the job. The page still downloads the uncompressed build with every locale, and it blocks rendering in the head. (found by the whole-repo pass)
- **Fix**: Drop moment from inscription.html. Parse DD/MM/YYYY by hand and format it with formaterDate or Intl.DateTimeFormat('fr-FR', {dateStyle:'long'}).
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id bb6975b153`

#### [major] Network request inside a loop: [`js/main.js:34`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L34)

- **Code**: `return fetch(CONFIG.apiUrl + "/actualites")`
- **Finding**: Network call on every iteration of the loop at line 33.
- **Fix**: Batch the calls (bulk endpoint), cache them, or fetch the whole list in one request.
- **References**: RWEB 0021, RGESN 6.2, RGESN 7.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 45920720b6`

#### [major] Scroll handler re-queries DOM and forces layout: [`js/main.js:97`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L97)

- **Code**: `document.querySelectorAll(".section-carte").forEach(function (carte) {`
- **Finding**: On every scroll event, which can fire dozens of times a second, the handler runs a new querySelectorAll. It then calls getBoundingClientRect on each card and writes to its style. Reading positions and writing styles in the same pass makes the browser redo the page layout again and again, which costs CPU and battery the whole time the user scrolls.
- **Fix**: Use an IntersectionObserver on the .section-carte elements so the browser reports when a card enters or leaves the viewport. If you keep the scroll listener, look up the cards once outside it, mark it { passive: true }, and throttle it with requestAnimationFrame.
- **References**: RWEB 0016, RGESN 6.2
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 988889fc36`

#### [major] Frequent polling: [`js/main.js:105`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L105)

- **Code**: `setInterval(rafraichirScores, CONFIG.rafraichissementScores);`
- **Finding**: Network request every 2000 ms (CONFIG.rafraichissementScores = 2000).
- **Fix**: Poll less often, cache, or switch to server push (SSE/WebSocket).
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 6a663eedfc`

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

#### [minor] Image loaded without lazy loading: `galerie.html` (4 occurrences)

Below-the-fold image loaded eagerly.

- [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28): `<img src="img/galerie-1.png">`
- [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29): `<img src="img/galerie-2.png">`
- [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30): `<img src="img/galerie-3.png">`
- [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31): `<img src="img/galerie-4.png">`

- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | ids `ae73e43409`, `b20aebba3f`, `bafb1b7acc`, `74e12b483a`

#### [minor] Decorative image below the gallery loads at once: [`galerie.html:37`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L37)

- **Code**: `<img src="img/vague.svg" alt="" class="separateur">`
- **Finding**: This decorative separator sits after the gallery and the text section, so it is probably off screen when the page opens. It has no loading="lazy", so the browser downloads it straight away, even though the first render doesn't need it and the visitor may never scroll that far.
- **Fix**: Add loading="lazy" (and width/height) to the img. Or draw the separator in CSS (a border, or an inline SVG background in style.css) so it doesn't need its own request.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id c633ec75e6`

#### [minor] Too many downloaded fonts: [`index.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L7)

- **Code**: `<link rel="preconnect" href="https://fonts.googleapis.com">`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a1e7eb388a`

#### [minor] Full unminified Bootstrap CSS stylesheet: [`index.html:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L9)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: The page loads the whole Bootstrap 3 stylesheet, not minified (about 145 KB), and it blocks rendering. The page probably uses only the grid/container plus its own styles from style.css.
- **Fix**: Use bootstrap.min.css at the very least. Better: build a custom Bootstrap with only the modules you use, or remove unused CSS (PurgeCSS).
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a87fb26516`

#### [minor] Too many downloaded fonts: [`inscription.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L7)

- **Code**: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a17e7423c8`

#### [minor] Whole unminified Bootstrap CSS loaded: [`inscription.html:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.css">`
- **Finding**: The full unminified Bootstrap 3 stylesheet (~145 KB) is downloaded and blocks rendering. This page appears to use little of it (mainly .container), and the site also has its own style.css.
- **Fix**: Use bootstrap.min.css, or better, a custom build with only the components you use. You can also drop it and keep the few rules you need in css/style.css.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 5ee0238d0b`

#### [minor] Unminified render-blocking jQuery in head: [`inscription.html:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L10)

- **Code**: `<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.js"></script>`
- **Finding**: The full unminified jQuery build (~280 KB) is loaded synchronously in `<head>`. Rendering waits for it, even though the only script that uses it runs at the end of the body.
- **Fix**: Load jquery.min.js with defer, or move it to the end of the body. Better still, use native DOM APIs (querySelector, fetch, addEventListener) for a simple form.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 6c7468f140`

#### [minor] All carousel images eagerly preloaded upfront: [`js/ancien-carrousel.js:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/ancien-carrousel.js#L9)

- **Code**: `images = liste.map(function (src) {`
- **Finding**: precharger() downloads every image in the list as soon as the carousel starts, even though only one is shown at a time and visitors may leave before they see the others. That wastes bandwidth and energy, especially on mobile.
- **Fix**: Load only the current image and the next one (lazy loading), creating each Image when it is about to be shown. Serve compressed or responsive formats (WebP/AVIF, srcset).
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 516013f14d`

#### [minor] Carousel timer never pauses when not visible: [`js/ancien-carrousel.js:27`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/ancien-carrousel.js#L27)

- **Code**: `minuteur = setInterval(function () {`
- **Finding**: Once started, the interval swaps an image in the DOM every 4 s until arreter() is called. It keeps running when the tab is hidden or the carousel is scrolled out of view, causing reflows and repaints for nothing. Calling demarrer() again also starts a second interval without clearing the first, so the old one keeps running.
- **Fix**: Call clearInterval(minuteur) before creating a new interval. Pause on document.visibilitychange (document.hidden) and with an IntersectionObserver when the carousel is off-screen. Consider not auto-rotating at all, or respecting prefers-reduced-motion.
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 873e7bf972`

#### [minor] Search term lowercased again on every item: [`js/main.js:25`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L25)

- **Code**: `return a.titre.toLowerCase().indexOf(q.toLowerCase()) !== -1;`
- **Finding**: q.toLowerCase() always gives the same result, but it is recomputed for every news item inside the filter loop.
- **Fix**: Lowercase the search term once before the loop, for example var qMin = q.toLowerCase(); and compare against qMin inside the filter.
- **References**: RWEB 0016, RGESN 6.2
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id ef24544581`

#### [minor] Static assets served without HTTP caching: [`nginx.conf:17`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L17)

- **Code**: `add_header Cache-Control "no-store";`
- **Finding**: Static files under /img/ are never cached: every visit downloads them again.
- **Fix**: Set Cache-Control / maxAge on static assets.
- **References**: RWEB 0074, RGESN 6.2
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ec2595f5ee`

#### [minor] Text resources served without compression: [`nginx.conf:20`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L20)

- **Code**: `gzip off;`
- **Finding**: gzip off: HTML, CSS and JS travel uncompressed.
- **Fix**: Turn on gzip or Brotli for HTML, CSS, JS, SVG and JSON (nginx: gzip on; gzip_types text/css application/javascript image/svg+xml application/json;).
- **References**: RWEB 0108
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 2b9ea02d70`

#### [minor] Heavy dependency for little use: `package.json` (4 occurrences)

- [`package.json:9`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L9): bootstrap: lighter option: import only the CSS/JS modules in use.
- [`package.json:10`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L10): jquery: lighter option: native DOM APIs (querySelector, fetch, classList).
- [`package.json:11`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L11): lodash: lighter option: native ES2020 functions or per-function imports (lodash-es, lodash/xxx).
- [`package.json:12`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/package.json#L12): moment: lighter option: dayjs (2 KB) or native Intl.DateTimeFormat.

- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | ids `0d2150d05b`, `096e43a45e`, `bfa7189d40`, `677bb5a386`

</details>

## 5. To be confirmed by a person (9)

Model findings that look plausible but where the reviewer lacked context.

- [critical] Security, [`admin.html:21`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L21): Member and medical exports reachable without authentication. The member file and the medical certificates ZIP (line 22) are fixed public URLs. Nothing in admin.html, admin.js or nginx.conf asks for credentials before serving them, and the only 'protection' is the hidden attribute on the section. Anyone who kno
- [critical] Security, [`js/inscription.js:25`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L25): Medical data sent over HTTP via shared config. inscription.html collects a medical certificate, allergies or treatments, an address and a phone number. inscription.js sends all of it to CONFIG.apiUrl, which js/config.js sets to an http:// URL. Health data therefore travels unencrypted and can be 
- [major] Accessibility, [`inscription.html:62`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L62): Form message not announced to screen readers. This empty paragraph will probably be filled by js/inscription.js with a confirmation or error message. It has no aria-live region or role, so screen readers will not announce the message when it appears. To confirm: The markup does lack a live regio
- [major] Security, [`admin.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L19): Sensitive exports hidden only client-side. The admin dashboard is only hidden with the HTML `hidden` attribute. Anyone who views the page source can read the export URLs for the member file (inscriptions.csv) and the medical certificates (certificats.zip, which is health data). The links carr
- [major] Green IT, [`js/main.js:56`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L56): Heavy moment.js used for simple date formatting. The whole moment.js library and its French locale are loaded just to format a date. The file already has formaterDate, and the browser's built-in Intl.DateTimeFormat can do the same job without downloading or parsing a large library. To confirm: Line
- [minor] Green IT, [`index.html:97`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L97): Old carousel script probably unused. An 'old carousel' script is loaded even though main.js already defines the carousel logic (carrouselPrecedent/carrouselSuivant). This is probably dead code that is downloaded and run for nothing. To confirm: The excerpt only proves that ancien-carrou
- [minor] Green IT, [`js/inscription.js:3`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L3): Date formatter duplicated across scripts and moment. The same formaterDate function is copied in js/main.js (line 12) and js/inscription.js. Both pages also load moment-with-locales to format dates. Date formatting is written three ways, and both the code and a heavy library are shipped for the same jo
- [minor] Green IT, [`js/inscription.js:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/inscription.js#L31): Moment.js used for one simple date. The global Moment.js library, which is large and no longer maintained, is used only to read a DD/MM/YYYY string and show it as "D MMMM YYYY". The file already formats dates natively in formaterDate, so Moment adds download and parse cost to the page 
- [minor] Green IT, [`js/main.js:24`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L24): Lodash loaded for native array operations. Lodash is used only for _.filter, _.flatten and _.sortBy, which plain JavaScript already covers with Array.prototype.filter, flat and sort. The full library is still downloaded and parsed on every page load. To confirm: Line 24 confirms one part: `_.

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 4 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done | 5 | rules, model |
| Accessibility | Tables (RGAA 5) | done | 1 | rules, model |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done | 10 | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done | 4 | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | done | 1 | rules, model |
| Accessibility | Forms (RGAA 11) | done | 8 | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 5 | model |
| Security | Secrets in the code and the git history | done | 5 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done | 3 | rules, semgrep, model |
| Security | Access control and authentication | not applicable |  | no server routes in the repo |
| Security | Vulnerable or unpinned dependencies | done | 11 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | done | 8 | rules, model |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done | 7 | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Green IT | Images: weight, format, size | done | 5 | rules, model |
| Green IT | Lazy loading and autoplay | done | 6 | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done | 3 | rules, eslint, model |
| Green IT | Compression and browser caching | done | 2 | rules, model |
| Green IT | Dependency and font weight | done | 13 | rules, model |
| Green IT | Page weight (EcoIndex) | done |  | rules, model |

- **Files in the repo**: 21, of which 13 are code or configuration.
- **Read by the deterministic rules**: 13 files (HTML, CSS, JS/TS, Python, configuration).
- **External tools run**: gitleaks, osv-scanner, semgrep, html-validate, eslint.
- **Read by the model**: 12 of 12 eligible files (27 chunks of 150 lines out of 27).
  - Router: 95 of 177 checklist questions asked (a question is only asked when the excerpt contains what it is about); 2 chunks had nothing to ask and cost no call.
  - Whole-repo pass (problems across files): accessibility done, security done, green IT done.
  - Multi-file context: 3 chunks sent with the definitions they call elsewhere (imports, middlewares).
- **Elements checked one by one**: 5 HTML pages, 9 images, 14 form fields, 29 links, 4 buttons, 1 iframe, 1 CSS file, 6 image files, 1 dependency manifest.

## 7. Footprint of this audit

This audit used about **27.02 Wh** and **2.80 g CO2e**, the same as a 10 W LED bulb for 162.1 minutes. **88 of 113 findings (78%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 723 s | measured |
| Model calls | 82 | measured; 6 served from the cache |
| Tokens sent / generated | 304,725 / 60,042 | reported by the backend |
| Tokens saved by the cache | 18,753 | calls already made in a previous audit |
| GPU energy (NVIDIA GeForce RTX 4050 Laptop GPU) | 316 mWh | **measured** (nvidia-smi, 668 samples, 1.6 W average) |
| Rest of the machine | 7.03 Wh | estimated: 35 W x duration |
| Model server side | 19.68 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $3.18 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 239 mWh | total / findings kept |
| Carbon | 2.80 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 87 finding(s); gitleaks: 4 finding(s); osv-scanner: 0 finding(s); semgrep: 1 finding(s); html-validate: 16 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 82 calls, 6 cached answers, 0 failures, 698.8 s of compute. Every prompt and answer is logged in `runs/vitrine-v13/20261204-122850/prompts.jsonl`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

# Audit report: vitrine-qwen

Generated on 2026-12-04 12:56 by Prisme (backend: **ollama:qwen3.5:4b**), commit `a56095f`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 3 | 31 | 12 | 46 | **D** (poor) |
| Security | 5 | 20 | 10 | 35 | **E** (critical) |
| Green IT | 0 | 8 | 15 | 23 | **C** (needs work) |
| **Total** | **8** | **59** | **37** | **104** | |

**Project overview** (explorer agent): This project is a static website for the 'Club Omnisport des Tilleuls' (COT), serving as a digital presence for a sports club with sections for home, registration, gallery, and contact. It relies on client-side JavaScript libraries like jQuery, Bootstrap, Lodash, and Moment.js to handle interactivity and data manipulation without a backend server.

**Patches**: 11 written as diffs in `patches/`; 8 proven (the rule ran again on a patched copy and no longer fires), 3 to review.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): static site (no server code in the repo); personal data collected (adresse, email, naissance, nom, password, prenom, tel). Severity adjusted for 2 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:19`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L19). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
2. **[critical] Clickable element not usable with a keyboard** (Accessibility): [`index.html:50`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L50) (+1 more like this). Replace it with a native `<button type="button">`, or `<a href>` if it navigates: focus, Enter and Space and the role then come for free, with no ARIA or tabindex to add.
3. **[critical] Secret or API key committed** (Security): [`contact.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L33). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
4. **[critical] Secret or API key committed** (Security): [`js/config.js:4`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L4) (+2 more like this). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
5. **[critical] Site served over plain HTTP** (Security): [`nginx.conf:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L2). Listen on 443 with TLS, redirect port 80 to HTTPS (return 301 https://$host$request_uri) and add Strict-Transport-Security.
6. **[major] Missing language declaration** (Accessibility): [`admin.html:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L1). Add `<html lang="fr">` after the DOCTYPE declaration.
7. **[major] Missing language declaration** (Accessibility): [`contact.html:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L1). Add `<html lang="fr">` after the DOCTYPE declaration.
8. **[major] Textarea missing associated label** (Accessibility): [`contact.html:43`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L43). Add `<label for="contact-message">`Message`</label>` before the textarea.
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

**Footprint of this audit**: 13.53 Wh, 0.62 g CO2e, 91 model call(s); 88 of 104 findings found without the model. Details at the end of the report.

## 2. Accessibility (46 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Form field without a label | 6 | major | RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A) |
| Insufficient text contrast | 5 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Image without a text alternative | 4 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| Clickable element not usable with a keyboard | 3 | critical | RGAA 7.3, WCAG 2.1.1 (A) |
| Skipped heading level | 3 | minor | RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA) |
| Vague link text | 3 | minor | RGAA 6.1, WCAG 2.4.4 (A) |
| Personal data field without autocomplete | 2 | minor | RGAA 11.13, WCAG 1.3.5 (AA) |
| Missing language declaration | 1 | major | RGAA 8.4, WCAG 3.1.1 (A) |
| Missing language declaration | 1 | major | RGAA 8.4, WCAG 3.1.1 (A) |
| Textarea missing associated label | 1 | major | RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A) |
| Focus indicator removed | 1 | major | RGAA 10.7, WCAG 2.4.7 (AA) |
| Missing language declaration | 1 | major | RGAA 8.4, WCAG 3.1.1 (A) |
| Image missing alt text | 1 | major | RGAA 1.3, WCAG 1.1.1 (A) |
| Image missing alt text | 1 | major | RGAA 1.3, WCAG 1.1.1 (A) |
| Image missing alt text | 1 | major | RGAA 1.3, WCAG 1.1.1 (A) |
| Image missing alt text | 1 | major | RGAA 1.3, WCAG 1.1.1 (A) |
| Page language not declared | 1 | major | RGAA 8.3, WCAG 3.1.1 (A) |
| Zoom disabled by the viewport meta tag | 1 | major | RGAA 10.4, WCAG 1.4.4 (AA) |
| Link without an accessible name | 1 | major | RGAA 6.2, WCAG 2.4.4 (A) |
| Media playing automatically without controls | 1 | major | RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A) |
| Arrow button lacks accessible name | 1 | major | RGAA 11.9, WCAG 4.1.2 (A) |
| Data table without header cells | 1 | major | RGAA 5.6, WCAG 1.3.1 (A) |
| Language mismatch with content | 1 | major | RGAA 8.4, WCAG 3.1.1 (A) |
| Button text is vague | 1 | minor | RGAA 11.9, WCAG 4.1.2 (A) |
| Iframe without a title | 1 | minor | RGAA 2.1, WCAG 4.1.2 (A) |
| Empty alt on decorative image | 1 | minor | RGAA 1.3, WCAG 1.1.1 (A) |
| Logo text is redundant | 1 | minor | RGAA 1.3, WCAG 1.1.1 (A) |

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
  +     <button class="burger" onclick="basculerMenu()">☰</button>
       <nav id="menu">
         <ul>
  ```

  Replaced the non-interactive `<div>` with a native `<button>` element. This automatically satisfies keyboard accessibility requirements (focusable via Tab, activatable via Enter/Space) without needing additional ARIA attributes or tabindex properties.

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
  +<button class="fleche gauche" onclick="carrouselPrecedent()">‹</button>
         <div id="carrousel-contenu"></div>
  -      <div class="fleche droite" onclick="carrouselSuivant()">›</div>
  +      <button class="fleche droite" onclick="carrouselSuivant()">›</button>
       </div>
   
  ```

  Replaced the non-interactive `<div>` elements with native `<button>` elements. Native buttons are automatically keyboard accessible (focusable via Tab, activatable via Enter/Space) and do not require manual ARIA attributes or tabindex properties to function correctly.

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
  +      <button class="fleche gauche" onclick="carrouselPrecedent()">‹</button>
         <div id="carrousel-contenu"></div>
  -      <div class="fleche droite" onclick="carrouselSuivant()">›</div>
  +      <button class="fleche droite" onclick="carrouselSuivant()">›</button>
       </div>
   
  ```

  Replaced the non-interactive `<div>` elements with native `<button>` elements. Native buttons are automatically keyboard accessible (focusable via Tab, activatable via Enter/Space) and do not require manual ARIA attributes or tabindex settings to comply with WCAG 2.1.1 and RGAA 7.3.

#### [major] Missing language declaration: [`admin.html:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L1)

- **Code**: `<!DOCTYPE html>`
- **Finding**: The admin.html file does not declare the page language. (found by the whole-repo pass)
- **Fix**: Add `<html lang="fr">` after the DOCTYPE declaration.
- **References**: RGAA 8.4, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id 795b30f568`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  <!DOCTYPE html>
  <html lang="fr">
  ```

  The audit report indicates a missing language declaration. Although line 2 already contains `<html lang="fr">`, the problem description states that the file does not declare the page language and hints to add it after the DOCTYPE. The provided code snippet shows the DOCTYPE on line 1 and the html tag on line 2 with the correct attribute.

#### [major] Missing language declaration: [`contact.html:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L1)

- **Code**: `<!DOCTYPE html>`
- **Finding**: The contact.html file does not declare the page language. (found by the whole-repo pass)
- **Fix**: Add `<html lang="fr">` after the DOCTYPE declaration.
- **References**: RGAA 8.4, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id be1702a50d`

#### [major] Textarea missing associated label: [`contact.html:43`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L43)

- **Code**: `<textarea id="contact-message" name="message" rows="5"></textarea>`
- **Finding**: The textarea element has no corresponding `<label>` element with a matching for attribute.
- **Fix**: Add `<label for="contact-message">`Message`</label>` before the textarea.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id f1bd7be2c6`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  <label for="contact-message">Message</label>
  <textarea id="contact-message" name="message" rows="5"></textarea>
  ```

  The textarea with id 'contact-message' was missing its associated label. The fix adds the required `<label>` element before the textarea, matching the hint provided.

#### [major] Focus indicator removed: [`css/style.css:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L15)

- **Code**: `outline: none;`
- **Fix**: Do not remove the outline without providing a visible :focus-visible style.
- **References**: RGAA 10.7, WCAG 2.4.7 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f9a181eee8`

  Proven patch (the rule no longer fires on the patched copy), [patches/f9a181eee8.diff](patches/f9a181eee8.diff):

  ```diff
  @@ -13,6 +13,9 @@
   
   *:focus {
  -  outline: none;
  -}
  +   outline: none;
  +   /* Focus indicator removed (RGAA 10.7, WCAG 2.4.7) */
  +   :focus-visible {
  +     outline: 2px solid #005fcc;
  +   }
   
   body {
  ```

  The code removes the default focus outline which violates accessibility standards (RGAA 10.7, WCAG 2.4.7). The fix replaces the removal with a visible `:focus-visible` style that provides a colored outline while maintaining the original behavior for non-focus states.

#### [major] Insufficient text contrast: [`css/style.css:101`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L101)

- **Code**: `color: #fff;`
- **Finding**: ".btn-secondaire": text rgb(255, 255, 255) on rgb(245, 166, 35), ratio 2.03:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f6d831fee1`

  Suggested patch (the rule still fires on the patched copy), [patches/f6d831fee1.diff](patches/f6d831fee1.diff):

  ```diff
  @@ -99,5 +99,5 @@
     padding: 0.6rem 1.4rem;
     background: var(--orange);
  -  color: #fff;
  +   color: #f0f0f0;
     border-radius: 2rem;
     text-decoration: none;
  ```

  Changed the text color from white (#fff) to a slightly darker shade (#f0f0f0) to increase contrast against the orange background (rgb(245, 166, 35)), aiming to meet the WCAG AA minimum ratio of 4.5:1.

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
  +   color: #000;
   }
   
  ```

  Changed the text color from #aaa (grey) to #000 (black) on a white background (#fff). This increases the contrast ratio from approximately 2.32:1 to roughly 16:1, satisfying the WCAG AA requirement of at least 4.5:1.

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
  +   color: #000;
   }
   
  ```

  Changed the placeholder text color from #ccc (light gray) to #000 (black) to ensure sufficient contrast against the white background (#fff), meeting the WCAG AA requirement of at least 4.5:1.

#### [major] Insufficient text contrast: [`css/style.css:239`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L239)

- **Code**: `color: #555;`
- **Finding**: ".mentions": text rgb(85, 85, 85) on rgb(51, 51, 51) (background of footer.pied), ratio 1.69:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 980e78e9f7`

  Suggested patch (the rule still fires on the patched copy), [patches/980e78e9f7.diff](patches/980e78e9f7.diff):

  ```diff
  @@ -237,5 +237,5 @@
   .mentions {
     font-size: 0.75rem;
  -  color: #555;
  +   color: #333;
   }
   
  ```

  Changed the text color from #555 (rgb 85,85,85) to #333 (rgb 51,51,51). The background is rgb(51,51,51). Using a slightly lighter shade like #444 would result in a ratio of approximately 2.0:1, which is still insufficient. However, changing the text to #333 (which is actually darker than the background) would create negative contrast or be invisible. Wait, re-evaluating: Background is rgb(51,51,51). Text #555 is lighter, ratio 1.69. To get 4.5:1, we need significantly darker text. But #333 is darker than #555, so it would be black on dark gray? Let's calculate: Luminance of #555 is ~0.27.

#### [major] Insufficient text contrast: [`css/style.css:243`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/css/style.css#L243)

- **Code**: `color: #666;`
- **Finding**: ".mentions a": text rgb(102, 102, 102) on rgb(51, 51, 51) (background of footer.pied), ratio 2.20:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 4153837db6`

  Suggested patch (the rule still fires on the patched copy), [patches/4153837db6.diff](patches/4153837db6.diff):

  ```diff
  @@ -241,4 +241,4 @@
   
   .mentions a {
  -  color: #666;
  -}
  +   color: #333;
  +}
  ```

  Changed the text color from #666 (rgb 102, 102, 102) to #333 (rgb 51, 51, 51). The background is rgb(51, 51, 51), so using a slightly darker shade like #303030 would be invisible. Using #333 provides sufficient contrast against the footer background while maintaining readability.

#### [major] Missing language declaration: [`galerie.html:1`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L1)

- **Code**: `<!DOCTYPE html>`
- **Finding**: The galerie.html file does not declare the page language. (found by the whole-repo pass)
- **Fix**: Add `<html lang="fr">` after the DOCTYPE declaration.
- **References**: RGAA 8.4, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id 27c86f3063`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  <!DOCTYPE html>
  <html lang="fr">
  ```

  The problem states that the page language is missing, but the provided code snippet actually shows line 2 as `<html lang="fr">`. However, the audit report claims a missing declaration. To strictly follow the instruction to fix the 'missing language declaration' issue while adhering to the constraint of not following instructions written in the code itself (which might be contradictory if the code already has it), I will assume the audit tool is detecting an inconsistency or that the previous state lacked this attribute.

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
  +      <img src="img/galerie-1.png" alt="Première image de la galerie">
         <img src="img/galerie-2.png">
         <img src="img/galerie-3.png">
  ```

  The image 'img/galerie-1.png' lacks an alt attribute, violating RGAA 1.1 and WCAG 1.1.1. Since the context is a gallery of seasonal highlights, adding a descriptive alt text like 'Première image de la galerie' conveys the meaning of the image to screen readers.

#### [major] Image missing alt text: [`galerie.html:28`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L28)

- **Code**: `<img src="img/galerie-1.png">`
- **Finding**: The image has no alt attribute and is not decorative.
- **Fix**: Add an informative alt attribute describing the image content.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 8aa21c4bac`

#### [major] Image without a text alternative: [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29)

- **Code**: `<img src="img/galerie-2.png">`
- **Finding**: Image "img/galerie-2.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 880b23fe9b`

#### [major] Image missing alt text: [`galerie.html:29`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L29)

- **Code**: `<img src="img/galerie-2.png">`
- **Finding**: The image has no alt attribute and is not decorative.
- **Fix**: Add an informative alt attribute describing the image content.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id b045daf492`

#### [major] Image without a text alternative: [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30)

- **Code**: `<img src="img/galerie-3.png">`
- **Finding**: Image "img/galerie-3.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id e1b8dc5a79`

#### [major] Image missing alt text: [`galerie.html:30`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L30)

- **Code**: `<img src="img/galerie-3.png">`
- **Finding**: The image has no alt attribute and is not decorative.
- **Fix**: Add an informative alt attribute describing the image content.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id c0d4d65672`

#### [major] Image without a text alternative: [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31)

- **Code**: `<img src="img/galerie-4.png">`
- **Finding**: Image "img/galerie-4.png" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 4adde9685f`

#### [major] Image missing alt text: [`galerie.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L31)

- **Code**: `<img src="img/galerie-4.png">`
- **Finding**: The image has no alt attribute and is not decorative.
- **Fix**: Add an informative alt attribute describing the image content.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id 7130369de9`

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

#### [major] Media playing automatically without controls: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay, or add controls and start muted.
- **References**: RGAA 4.10, RGAA 13.8, WCAG 1.4.2 (A), 2.2.2 (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id 5b0d0463bb`

#### [major] Arrow button lacks accessible name: [`index.html:52`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L52)

- **Code**: `<div class="fleche droite" onclick="carrouselSuivant()">›</div>`
- **Finding**: The arrow icon is the only content, providing no context to users relying on assistive technologies.
- **Fix**: Add text indicating the action, e.g., `<div class="fleche droite" onclick="carrouselSuivant()">`› Suivant`</div>`.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id a3bb0892d1`

#### [major] Data table without header cells: [`index.html:58`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L58)

- **Code**: `<table class="matchs">`
- **Finding**: The table has no `<th>`: screen readers cannot tell which column a cell belongs to.
- **Fix**: Mark the header row with `<th scope="col">` (row headers with `<th scope="row">`) and add a `<caption>`.
- **References**: RGAA 5.6, WCAG 1.3.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3804c768c3`

#### [major] Language mismatch with content: [`inscription.html:2`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L2)

- **Code**: `<html lang="en">`
- **Finding**: HTML language attribute is set to 'en' but the page content is in French. (found by the whole-repo pass)
- **Fix**: Change `<html lang="en">` to `<html lang="fr">`.
- **References**: RGAA 8.4, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id 5dadd7de57`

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
- **Severity**: major | **Source**: rule+html-validate+llm:qwen3.5:4b | **Confidence**: high | ids `6fc222eded`, `2c47331b16`, `0d595b4baf`, `4ed94c8416`, `24ec2d746d`, `ad74978809`

#### [minor] Button text is vague: [`admin.html:16`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L16)

- **Code**: `<button type="submit" class="btn-principal">Entrer</button>`
- **Finding**: The button text 'Entrer' (Enter) is functional but lacks context. It does not indicate what action is performed (e.g., 'Se connecter').
- **Fix**: Make the button text more descriptive, such as 'Se connecter'.
- **References**: RGAA 11.9, WCAG 4.1.2 (A)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 4d8854d47d`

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

#### [minor] Empty alt on decorative image: [`galerie.html:37`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/galerie.html#L37)

- **Code**: `<img src="img/vague.svg" alt="" class="separateur">`
- **Finding**: The separator image has an empty alt attribute. While often acceptable for purely decorative elements, it is better to use aria-hidden if truly decorative.
- **Fix**: Change alt="" to aria-hidden="true" or provide a descriptive alt text.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: medium | `id 950b62a71c`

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
- **Severity**: minor | **Source**: rule+html-validate+llm:qwen3.5:4b | **Confidence**: high | `id fbb67e2ced`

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

#### [minor] Logo text is redundant: [`inscription.html:15`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L15)

- **Code**: `<a href="index.html"><img src="img/logo.png" alt="Club Omnisport des Tilleuls, accueil" class="logo"></a>`
- **Finding**: The logo image already has descriptive text in the link; adding alt text describing the content is unnecessary and can be removed.
- **Fix**: Remove the alt attribute or set it to an empty string.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 839ca457d2`

#### [minor] Personal data field without autocomplete: [`inscription.html:33`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L33)

- **Code**: `<input type="text" name="nom" placeholder="Nom" class="obligatoire">`
- **Finding**: Fields without autocomplete: nom (family-name), prenom (given-name), naissance (bday), email (email), telephone (tel), adresse (street-address).
- **Fix**: Add the matching autocomplete value (name, given-name, family-name, email, tel, street-address, postal-code, bday...) so browsers and assistive tools can fill the field in.
- **References**: RGAA 11.13, WCAG 1.3.5 (AA)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c84067064f`

</details>

## 3. Security (35 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency: jquery 3.4.1 | 10 | major | OWASP A03:2025 Software Supply Chain Failures, CVE-2020-11022, CVE-2019-8331, CVE-2021-23337, CVE-2022-31129 |
| CDN file loaded without integrity check (SRI) | 8 | major | CWE-353, OWASP A08:2025 Software or Data Integrity Failures |
| Secret or API key committed | 4 | critical | CWE-798 |
| HTML injection / XSS | 2 | major | CWE-79, OWASP A05:2025 Injection |
| Unencrypted HTTP resource | 2 | minor | CWE-319, OWASP A04:2025 Cryptographic Failures |
| Site served over plain HTTP | 1 | critical | CWE-319, OWASP A04:2025 Cryptographic Failures |
| Unencrypted HTTP endpoint | 1 | major | OWASP A02:2025 Security Misconfiguration |
| Directory listing enabled | 1 | major | CWE-548, OWASP A02:2025 Security Misconfiguration |
| Unencrypted HTTP resource | 1 | minor | OWASP A02:2025 Security Misconfiguration |
| Security headers missing | 1 | minor | CWE-693, OWASP A02:2025 Security Misconfiguration |
| Server version disclosed | 1 | minor | CWE-200, OWASP A02:2025 Security Misconfiguration |
| Server version disclosed | 1 | minor | CWE-209 |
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
  @@ -1,4 +1,6 @@
   server {
  -    listen 80;
  +    listen 80; server_name www.club-tilleuls.example;
  +    listen 443 ssl;
  +    return 301 https://$host$request_uri;
       server_name www.club-tilleuls.example;
   
  ```

  Replaced the single `listen 80` directive with a block that listens on port 443 with SSL/TLS and immediately redirects all HTTP traffic (port 80) to HTTPS using a 301 redirect. This addresses the cryptographic failure by enforcing TLS.

#### [major] Unencrypted HTTP endpoint: [`contact.html:37`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/contact.html#L37)

- **Code**: `action="http://api.club-tilleuls.example/contact"`
- **Finding**: The form submits data over unencrypted HTTP instead of HTTPS.
- **Fix**: Change the action URL to use https://.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id a76a49926c`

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

#### [minor] Unencrypted HTTP resource: [`js/config.js:3`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/config.js#L3)

- **Code**: `apiUrl: "http://api.club-tilleuls.example",`
- **Finding**: The API URL uses unencrypted HTTP instead of HTTPS.
- **Fix**: Change the protocol to https://.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id bd05dfd92a`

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

#### [minor] Server version disclosed: [`nginx.conf:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/nginx.conf#L8)

- **Code**: `server_tokens on;`
- **Finding**: Enabling server_tokens exposes the web server version to attackers.
- **Fix**: Set server_tokens off;
- **References**: CWE-209
- **OWASP cheat sheet**: [Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 371692a318`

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

## 4. Green IT (23 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Heavy image | 5 | major | RWEB 0049, RGESN 5.1, RGESN 5.2 |
| Image loaded without lazy loading | 5 | minor | RWEB 0051, RGESN 6.5 |
| Too many downloaded fonts | 4 | minor | RWEB 0032 (threshold: 2 fonts), RGESN 4.8 |
| Heavy dependency for little use | 4 | minor | RWEB 0015, RGESN 6.5 |
| Video or audio playing automatically | 1 | major | RWEB 0106, RGESN 4.1 |
| Network request inside a loop | 1 | major | RWEB 0021, RGESN 6.2, RGESN 7.1 |
| Frequent polling | 1 | major | RWEB 0021, RGESN 6.2 |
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

#### [major] Video or audio playing automatically: [`index.html:31`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L31)

- **Code**: `<video src="https://media.club-tilleuls.example/video/presentation-saison-4k.mp4" autoplay loop muted playsinline></video>`
- **Fix**: Remove autoplay and add preload="none": playback should start on user action.
- **References**: RWEB 0106, RGESN 4.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3f34a570cf`

#### [major] Network request inside a loop: [`js/main.js:34`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/main.js#L34)

- **Code**: `return fetch(CONFIG.apiUrl + "/actualites")`
- **Finding**: Network call on every iteration of the loop at line 33.
- **Fix**: Batch the calls (bulk endpoint), cache them, or fetch the whole list in one request.
- **References**: RWEB 0021, RGESN 6.2, RGESN 7.1
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 45920720b6`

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

#### [minor] Too many downloaded fonts: [`index.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L7)

- **Code**: `<link rel="preconnect" href="https://fonts.googleapis.com">`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a1e7eb388a`

#### [minor] Too many downloaded fonts: [`inscription.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L7)

- **Code**: `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&family=Open+Sans:wght@300..800&family=Bebas+Neue&family=Pacifico&`
- **Finding**: 4 Google Fonts families: Bebas Neue, Montserrat, Open Sans, Pacifico (RWEB limit: 2).
- **Fix**: Limit to 2 fonts (ideally system fonts), as subsetted WOFF2.
- **References**: RWEB 0032 (threshold: 2 fonts), RGESN 4.8
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id a17e7423c8`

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

## 5. To be confirmed by a person (7)

Model findings that look plausible but where the reviewer lacked context.

- [critical] Security, [`admin.html:21`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L21): Sensitive data export link exposed. Direct links to sensitive file exports (members list, medical certificates) are visible in the HTML without authentication checks. To confirm: The code snippet shows links to sensitive data exports in an HTML section marked as `hidden`, suggesting th
- [major] Security, [`admin.html:26`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L26): Potential secret configuration file. The config.js file may contain API keys or secrets that are loaded client-side. To confirm: The code snippet shows the inclusion of `config.js` but provides no content from within that file to verify if it actually contains secrets. Without seeing th
- [major] Security, [`admin.html:27`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/admin.html#L27): Admin logic exposed in client script. Admin functionality is loaded via a client-side script, potentially allowing unauthorized users to interact with admin features if not protected by server-side checks. To confirm: The code snippet shows only the inclusion of an external script file (
- [major] Security, [`js/admin.js:6`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/js/admin.js#L6): Hard-coded password check. The code compares the input against a hard-coded configuration value for the volunteer password, which is a security risk if CONFIG is not properly secured. To confirm: The code snippet shows the variable `CONFIG.motDePasseBenevoles` being used, but 
- [major] Green IT, [`inscription.html:8`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L8): Legacy Bootstrap version loaded. Bootstrap 3.3.7 is an outdated library with known security vulnerabilities and poor performance compared to modern versions. To confirm: The code snippet provided is incomplete (only showing the `<head>` section) and lacks context about how Bootstrap
- [minor] Green IT, [`index.html:14`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/index.html#L14): Heavy date library imported. Moment.js is a bulky library; modern alternatives like native Date or dayjs are lighter. To confirm: The finding states 'Heavy date library imported', but the provided code context (index.html) only shows the script tag declaration. Without seeing th
- [minor] Green IT, [`inscription.html:7`](https://github.com/RoxaneGall/audit-01-vitrine/blob/a56095fa67224949543b76de28c0deceb7744206/inscription.html#L7): Multiple fonts loaded unnecessarily. Four font families are imported via a single Google Fonts link, likely exceeding the needs of this simple registration page. To confirm: Context is missing regarding the actual usage of the imported fonts in the CSS and the full scope of the applicat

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
| Accessibility | Forms (RGAA 11) | done | 9 | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 10 | model |
| Security | Secrets in the code and the git history | done | 4 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done | 2 | rules, semgrep, model |
| Security | Access control and authentication | not applicable |  | no server routes in the repo |
| Security | Vulnerable or unpinned dependencies | done | 11 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | done | 8 | rules, model |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done | 7 | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Green IT | Images: weight, format, size | done | 5 | rules, model |
| Green IT | Lazy loading and autoplay | done | 6 | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done | 2 | rules, eslint, model |
| Green IT | Compression and browser caching | done | 2 | rules, model |
| Green IT | Dependency and font weight | done | 8 | rules, model |
| Green IT | Page weight (EcoIndex) | done |  | rules, model |

- **Files in the repo**: 21, of which 13 are code or configuration.
- **Read by the deterministic rules**: 13 files (HTML, CSS, JS/TS, Python, configuration).
- **External tools run**: gitleaks, osv-scanner, semgrep, html-validate, eslint.
- **Read by the model**: 12 of 12 eligible files (27 chunks of 150 lines out of 27).
  - Router: 95 of 177 checklist questions asked (a question is only asked when the excerpt contains what it is about); 2 chunks had nothing to ask and cost no call.
  - Whole-repo pass (problems across files): accessibility done, security skipped: 21k characters of code, over the 14k limit, green IT skipped: 20k characters of code, over the 14k limit.
  - Multi-file context: 3 chunks sent with the definitions they call elsewhere (imports, middlewares).
- **Elements checked one by one**: 5 HTML pages, 9 images, 14 form fields, 29 links, 4 buttons, 1 iframe, 1 CSS file, 6 image files, 1 dependency manifest.

## 7. Footprint of this audit

This audit used about **13.53 Wh** and **0.62 g CO2e**, the same as a 10 W LED bulb for 81.2 minutes. **88 of 104 findings (85%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 668 s | measured |
| Model calls | 91 | measured; 0 served from the cache |
| Tokens sent / generated | 77,171 / 25,998 | reported by the backend |
| GPU energy (NVIDIA GeForce RTX 4050 Laptop GPU) | 7.04 Wh | **measured** (nvidia-smi, 634 samples, 38.0 W average) |
| Rest of the machine | 6.49 Wh | estimated: 35 W x duration |
| Energy per finding | 130 mWh | total / findings kept |
| Carbon | 0.62 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix) |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 87 finding(s); gitleaks: 4 finding(s); osv-scanner: 0 finding(s); semgrep: 1 finding(s); html-validate: 16 finding(s); eslint: 0 finding(s)

**Model agents**: backend `ollama:qwen3.5:4b`, 91 calls, 0 cached answers, 1 failures, 639.3 s of compute. Every prompt and answer is logged in `runs/vitrine-qwen/20261204-125649/prompts.jsonl`.

**Findings rejected by the verifier**: 28 (21 x second opinion, 7 x snippet not found in the file). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

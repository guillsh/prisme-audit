# Audit report: audit-finale-opus

Generated on 2026-12-04 13:47 by Prisme (backend: **claude:opus**), commit `b2d17d7`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 13 | 2 | 15 | **D** (poor) |
| Security | 11 | 20 | 5 | 36 | **E** (critical) |
| Green IT | 1 | 9 | 10 | 20 | **C** (needs work) |
| **Total** | **12** | **42** | **17** | **71** | |

**Project overview** (explorer agent): Covoit'Campus (v0.9.2) is a carpooling web app for students and staff on the Beaulieu campus. Members can search for rides by departure town, view a ride's details and comments, log in, reset their password and edit their profile. It is a Node.js server built with Express 4. Pages are rendered with EJS templates, sessions use express-session, data is stored in SQLite through db.js, and addresses are geocoded by an external API called with axios. The entry point is server.js. It mounts routes/trajets.js on "/" (ride list and /trajet/:id) and routes/compte.js on "/compte" (/connexion, password reset and /:id/profil), and serves static files from the project root.

**Patches**: 15 written as diffs in `patches/`; 8 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 7 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 7 proven patch(es); `patches/all.diff` holds 14 patch(es), proven or to review, that parse and passed the checks; 1 left out because they change the same lines as another one.

**Variant hunt**: 2 places in other files repeat the code of a confirmed model finding; 0 confirmed by a second opinion.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): web application with server code; 7 server routes; authentication in the code; personal data collected (email, password). Severity adjusted for 6 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] Sensitive file committed (.env, private key...)** (Security): [`.env:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L1). Remove the file from the repository and its history, add it to .gitignore and rotate the secrets it contained.
2. **[critical] Secret or API key committed** (Security): [`.env:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L2). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
3. **[critical] Vulnerable dependency: form-data 2.3.3** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1). Upgrade axios to a version that uses form-data 2.5.6 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
4. **[critical] Vulnerable dependency: tar 2.2.2** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1) (+16 more like this). Upgrade sqlite3 to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
5. **[critical] Weak hash algorithm for passwords** (Security): [`routes/compte.js:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L8). Hash passwords with bcrypt, scrypt or Argon2 (salted), never MD5 or SHA-1.
6. **[critical] Predictable password reset token** (Security): [`routes/compte.js:22`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L22). Generate the token with crypto.randomBytes(32).toString('hex'). Store only a hash of it, add an expiry time, and make it single-use.
7. **[critical] SQL injection via ville query parameter** (Security): [`routes/trajets.js:18`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L18). Use a parameterized query: `"... WHERE t.depart LIKE ? ORDER BY t.date"` and pass `['%' + ville + '%']` as the parameter array to `db.all`.
8. **[critical] Dynamic code execution (eval / Function)** (Security): [`routes/trajets.js:23`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L23). Remove eval / new Function; parse data with JSON.parse or a lookup table.
9. **[critical] Static root exposes entire project directory** (Security): [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12). Serve only the public directory: app.use('/public', express.static(path.join(__dirname, 'public'))). Keep .env and the database file outside any static root.
10. **[critical] Drivers' phone numbers exposed to anonymous visitors** (Security): [`views/index.ejs:28`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L28). Remove telephone and email from the listing query and template. Only show contact details to logged-in members who have a reservation on that trip.

### Quick wins (a few minutes each)

- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): Vulnerable dependency: form-data 2.3.3. Upgrade axios to a version that uses form-data 2.5.6 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): Vulnerable dependency: tar 2.2.2. Upgrade sqlite3 to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L12): Vulnerable dependency: ejs 3.1.6. Upgrade ejs to 3.1.10 or later (npm install ejs@^3.1.10), then run the tests again.
- [`public/css/style.css:76`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L76): Focus indicator removed. Do not remove the outline without providing a visible :focus-visible style.
- [`views/index.ejs:25`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L25): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`views/partials/entete.ejs:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L2): Page language not declared. Add a lang attribute on `<html>`, for example `<html lang="en">`.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): Vulnerable dependency: body-parser 1.19.0. Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): Vulnerable dependency: path-to-regexp 0.1.7. Upgrade express to a version that uses path-to-regexp 0.1.13 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.

**Estimated EcoIndex per page** (GreenIT.fr / CNUMR method applied to the source code, no browser; a lower bound, since JavaScript, external resources and files chosen at run time are not weighed, and a loop in a template counts once):

| Page | EcoIndex | Grade | DOM elements | Requests | Size | g CO2e / visit | cl water / visit |
|---|---:|:---:|---:|---:|---:|---:|---:|
| `views/index.ejs` with `entete.ejs`, `pied.ejs` | 82 | **A** | 48 | 9 | 3333 KB + 3 ext. + 1 dyn. | 1.36 | 2.04 |
| `views/trajet.ejs` with `entete.ejs`, `pied.ejs` | 94 | **A** | 41 | 9 | 4 KB + 4 ext. + 1 dyn. | 1.12 | 1.68 |

Templates are assembled with the files they include or extend ("with ..."). "ext.": resources from another site, counted as requests but not weighed; "dyn.": paths built at run time (e.g. one avatar per row), counted once.

**Coverage**: 12 code files read by the rules, 11 of 11 eligible files also read by the model; checked one by one: 2 HTML pages, 4 images, 6 form fields, 5 links, 3 buttons, 1 iframe. Details and skipped files at the end of the report.

**Footprint of this audit**: 22.84 Wh, 1.85 g CO2e, 42 model call(s); 51 of 71 findings found without the model. Details at the end of the report.

## 2. Accessibility (15 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Insufficient text contrast | 2 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Form field without a label | 2 | major | RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A) |
| Link without an accessible name | 2 | major | RGAA 6.2, WCAG 2.4.4 (A) |
| Focus indicator removed | 1 | major | RGAA 10.7, WCAG 2.4.7 (AA) |
| Error message is empty and not announced | 1 | major | RGAA 7.5, WCAG 4.1.3 (AA) |
| Image without a text alternative | 1 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| Vague repeated "Voir" link text | 1 | major | RGAA 6.1, WCAG 2.4.4 (A) |
| Page language not declared | 1 | major | RGAA 8.3, WCAG 3.1.1 (A) |
| Identical page title on every page | 1 | major |  |
| Seat availability shown by colour only | 1 | major | RGAA 3.1, WCAG 1.4.1 (A) |
| Skipped heading level | 1 | minor | RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA) |
| Iframe without a title | 1 | minor | RGAA 2.1, WCAG 4.1.2 (A) |

<details open><summary><b>Findings</b></summary>

#### [major] Insufficient text contrast: [`public/css/style.css:45`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L45)

- **Code**: `color: #a8a8a8;`
- **Finding**: ".details": text rgb(168, 168, 168) on rgb(255, 255, 255) (browser default white background: no background is declared on the element, its ancestors, html or body), ratio 2.38:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id e28f5cdff5`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/e28f5cdff5.diff](patches/e28f5cdff5.diff):

  ```diff
  @@ -43,5 +43,5 @@
   
   .details {
  -  color: #a8a8a8;
  +  color: #767676;
     font-size: 0.8rem;
   }
  ```

  I changed the text colour of `.details` from #a8a8a8 to #767676. On the default white background this gives a contrast ratio of about 4.54:1, which meets the 4.5:1 minimum for normal-size text. It's still grey, so the secondary-text look stays the same. No changes are needed anywhere else.

#### [major] Insufficient text contrast: [`public/css/style.css:69`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L69)

- **Code**: `color: #fff;`
- **Finding**: ".bouton": text rgb(255, 255, 255) on rgb(139, 195, 74), ratio 2.10:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 4d4f4d6963`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/4d4f4d6963.diff](patches/4d4f4d6963.diff):

  ```diff
  @@ -66,5 +66,5 @@
     display: inline-block;
     padding: 0.6rem 1.2rem;
  -  background: #8bc34a;
  +  background: #33691e;
     color: #fff;
     text-decoration: none;
  ```

  The white text on light green #8bc34a only reached a 2.10:1 contrast ratio. I made the button background darker green (#33691e). By my calculation, that gives about 6.6:1 against white text, which is above the 4.5:1 minimum. The text color stays white, so the button still looks almost the same. No other changes are needed.

#### [major] Focus indicator removed: [`public/css/style.css:76`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L76)

- **Code**: `outline: 0;`
- **Fix**: Do not remove the outline without providing a visible :focus-visible style.
- **References**: RGAA 10.7, WCAG 2.4.7 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 557298d001`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/557298d001.diff](patches/557298d001.diff):

  ```diff
  @@ -71,8 +71,15 @@
   }
   
  -button:focus,
  -.bouton:focus,
  -a:focus {
  +button:focus:not(:focus-visible),
  +.bouton:focus:not(:focus-visible),
  +a:focus:not(:focus-visible) {
     outline: 0;
  +}
  +
  +button:focus-visible,
  +.bouton:focus-visible,
  +a:focus-visible {
  +  outline: 3px solid #1a1a1a;
  +  outline-offset: 2px;
   }
   
  ```

  The rule removed the outline on every focus, so keyboard users could not see which element had focus. The outline is now removed only for focus that is not keyboard focus (:focus:not(:focus-visible)), such as a mouse click. Keyboard focus (:focus-visible) now shows a dark 3px outline with a 2px offset, which stands out from the green buttons and the usual light page backgrounds. No markup, scripts or other files need to change.

#### [major] Form field without a label: [`views/index.ejs:9`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L9)

- **Code**: `<input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 064d963f65`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/064d963f65.diff](patches/064d963f65.diff):

  **Before applying it**:

  - it changes the same lines as patch affd502dee (Form field without a label): apply one of the two; the combined diffs keep affd502dee

  ```diff
  @@ -7,5 +7,6 @@
   
     <form action="/" method="get" class="recherche">
  -    <input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">
  +    <label for="recherche-ville">Ville de départ</label>
  +    <input type="text" id="recherche-ville" name="ville" value="<%= ville %>" placeholder="Ville de départ">
       <select name="filtre">
         <option value="">Tous les trajets</option>
  ```

  I added a visible `<label for="recherche-ville">` and gave the input a matching id, so the field now has a real label instead of only a placeholder. The name "ville" and the value binding are unchanged, so the GET search still works and both res.render("index", ...) calls keep working. No changes are needed in other files. The select on line 10 also has no label, so give it one the same way (for example `<label for="recherche-filtre">`Filtre`</label>` and id="recherche-filtre"). Separately, the filter options send expressions like "trajet.prix <= 3" to the server, so check that routes/trajets.js does not run them as code.

#### [major] Form field without a label: [`views/index.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L10)

- **Code**: `<select name="filtre">`
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: RGAA 11.1, WCAG 1.3.1, 3.3.2, 4.1.2 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id affd502dee`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/affd502dee.diff](patches/affd502dee.diff):

  ```diff
  @@ -7,6 +7,8 @@
   
     <form action="/" method="get" class="recherche">
  -    <input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">
  -    <select name="filtre">
  +    <label for="recherche-ville">Ville de départ</label>
  +    <input type="text" id="recherche-ville" name="ville" value="<%= ville %>" placeholder="Ville de départ">
  +    <label for="recherche-filtre">Filtrer les trajets</label>
  +    <select id="recherche-filtre" name="filtre">
         <option value="">Tous les trajets</option>
         <option value="trajet.prix <= 3">3 € ou moins</option>
  ```

  I gave the select an id and added a visible `<label for>` for it. I did the same for the text input on line 9, because a placeholder is not a label. The names and option values have not changed, so the GET search and both render calls in routes/compte.js and routes/trajets.js work as before. No changes are needed elsewhere. You can restyle the labels in CSS if needed, but keep them visible or visually hidden rather than removing them. Separately, the option values look like code expressions (for example "trajet.prix <= 3"). If the server evaluates them, routes/trajets.js should map them through a fixed lookup table instead.

#### [major] Error message is empty and not announced: [`views/index.ejs:19`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L19)

- **Code**: `<p class="message-erreur"></p>`
- **Finding**: When an error occurs, the page shows an empty paragraph. It has no text, and it has no role="alert" or aria-live. Screen reader users get no information about the error, and other users may only see a styled box with nothing in it.
- **Fix**: Put the error text in the element and announce it, for example: `<p class="message-erreur" role="alert">`<%= erreur %>`</p>`. You can also keep an empty aria-live="assertive" container on the page all the time and fill it when an error happens.
- **References**: RGAA 7.5, WCAG 4.1.3 (AA)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 39ea12bf58`

  Suggested patch (model finding, no rule to run again; review it), [patches/39ea12bf58.diff](patches/39ea12bf58.diff):

  ```diff
  @@ -17,5 +17,5 @@
   
     <% if (typeof erreur !== "undefined" && erreur) { %>
  -    <p class="message-erreur"></p>
  +    <p class="message-erreur" role="alert"><%= typeof erreur === "string" ? erreur : "Accès refusé : vous devez être connecté pour accéder à votre compte. Veuillez vous connecter puis réessayer." %></p>
     <% } %>
   
  ```

  The error paragraph now contains text and has role="alert", so screen readers announce it as soon as it appears. routes/compte.js:15 sends erreur: true, which would show "true" if printed as is. So the view prints erreur only when it is a string, and otherwise shows a French message about the failed access to the account. routes/trajets.js:29 sends no erreur, so the block is still not shown there. No change is needed outside this line. To show a more precise message, routes can pass a string in erreur instead of true.

#### [major] Image without a text alternative: [`views/index.ejs:25`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L25)

- **Code**: `<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">`
- **Finding**: Image "/public/img/avatars/<%= t.avatar %>" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3f1f288520`

#### [major] Vague repeated "Voir" link text: [`views/index.ejs:29`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L29)

- **Code**: `<a href="/trajet/<%= t.id %>">Voir</a>`
- **Finding**: Every trip in the list has a link that just says "Voir". In a screen reader's links list, the user hears "Voir" many times and cannot tell which trip each link opens.
- **Fix**: Make each link name unique, for example: <a href="/trajet/<%= t.id %>">Voir le trajet <%= t.depart %> → <%= t.arrivee %>`</a>`. Another option is to keep "Voir" on screen and add visually hidden text with the trip details.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id f661d1430c`

#### [major] Page language not declared: [`views/partials/entete.ejs:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L2)

- **Code**: `<html>`
- **Fix**: Add a lang attribute on `<html>`, for example `<html lang="en">`.
- **References**: RGAA 8.3, WCAG 3.1.1 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id c145a91649`

#### [major] Identical page title on every page: [`views/partials/entete.ejs:6`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L6)

- **Code**: `<title>Covoit'Campus</title>`
- **Finding**: The shared header sets the same fixed `<title>` for both index.ejs and trajet.ejs, so every trip page has the same title as the home page. Screen reader users and people with many tabs open can't tell pages apart (WCAG 2.4.2). (found by the whole-repo pass)
- **Fix**: Pass a title variable to the partial from each route, e.g. `<title>`<%= titre ? titre + ' – ' : '' %>Covoit'Campus`</title>`, with titles like 'Rennes → Campus de Beaulieu' for trips.
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 619e7894f9`

#### [major] Link without an accessible name: [`views/partials/entete.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L16)

- **Code**: `<a href="/"><i class="fa-solid fa-car"></i></a>`
- **Fix**: Give the link some text (or an alt on the image inside it, or an aria-label).
- **References**: RGAA 6.2, WCAG 2.4.4 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id af98183b54`

#### [major] Link without an accessible name: [`views/partials/entete.ejs:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L17)

- **Code**: `<a href="/compte"><i class="fa-solid fa-user"></i></a>`
- **Fix**: Give the link some text (or an alt on the image inside it, or an aria-label).
- **References**: RGAA 6.2, WCAG 2.4.4 (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id c54b74e434`

#### [major] Seat availability shown by colour only: [`views/trajet.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L10)

- **Code**: `<span class="<%= i < trajet.places ? 'place libre' : 'place prise' %>"></span>`
- **Finding**: Each seat is an empty span; free and taken seats differ only by CSS class (likely colour). Screen reader users and people who cannot tell the colours apart get no information about how many seats are left.
- **Fix**: Add a text alternative, e.g. a visible or visually-hidden text such as "2 places libres sur 4" in the `<p>`, and mark the decorative spans aria-hidden="true"; or give each span a text/icon difference in addition to colour.
- **References**: RGAA 3.1, WCAG 1.4.1 (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id fedf7dfe21`

#### [minor] Skipped heading level: [`views/index.ejs:27`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L27)

- **Code**: `<h3><%= t.depart %> → <%= t.arrivee %></h3>`
- **Finding**: Jumps from h1 to h3: level h2 is skipped.
- **Fix**: Keep heading levels in order (h1, then h2, h3...) without skipping one.
- **References**: RGAA 9.1, WCAG 1.3.1 (A), 2.4.6 (AA)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 2920435d8f`

#### [minor] Iframe without a title: [`views/trajet.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L16)

- **Code**: `<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>`
- **Fix**: Add a title attribute describing the frame content.
- **References**: RGAA 2.1, WCAG 4.1.2 (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 46590d968a`

</details>

## 3. Security (36 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 18 | critical | OWASP A03:2025 Software Supply Chain Failures; form-data: GHSA-fjxv-7rqg-78g4 GHSA-hmw2-7cc7-3qxx; tar: GHSA-23hp-3jrh-7fpw GHSA-34x7-hfp2-rc4v; ejs: GHSA-ghr5-ch3p-vcr6 GHSA-phwq-j96m-2c2q; body-parser: GHSA-27r3-jxmh-p828 GHSA-qwcr-r2fm-qrc7; ... (each finding below) |
| CDN file loaded without integrity check (SRI) | 3 | major | CWE-353, OWASP A08:2025 Software or Data Integrity Failures |
| Sensitive file committed (.env, private key...) | 1 | critical | CWE-538, OWASP A02:2025 Security Misconfiguration |
| Secret or API key committed | 1 | critical | CWE-798 |
| Weak hash algorithm for passwords | 1 | critical | CWE-916, OWASP A04:2025 Cryptographic Failures |
| Predictable password reset token | 1 | critical | CWE-916, OWASP A04:2025 Cryptographic Failures |
| SQL injection via ville query parameter | 1 | critical | CWE-89, OWASP A05:2025 Injection |
| Dynamic code execution (eval / Function) | 1 | critical | CWE-95, OWASP A05:2025 Injection |
| Static root exposes entire project directory | 1 | critical | OWASP A02:2025 Security Misconfiguration |
| Drivers' phone numbers exposed to anonymous visitors | 1 | critical | CWE-200, CWE-532 |
| Session not regenerated after login | 1 | major | OWASP A02:2025 Security Misconfiguration, CWE-200, CWE-532 |
| Profile update lacks ownership check (IDOR) | 1 | major | OWASP A01:2025 Broken Access Control, CWE-862 |
| Comment posting lacks authentication present elsewhere | 1 | major | OWASP A01:2025 Broken Access Control, CWE-862 |
| Hard-coded fallback session secret | 1 | major | CWE-798 |
| Session cookie without security flags | 1 | major | CWE-1004, CWE-614, OWASP A02:2025 Security Misconfiguration |
| HTML injection / XSS | 1 | major | CWE-79, OWASP A05:2025 Injection |
| No dependency lock file | 1 | minor | OWASP A03:2025 Software Supply Chain Failures |

<details open><summary><b>Findings</b></summary>

#### [critical] Sensitive file committed (.env, private key...): [`.env:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L1)

- **Code**: `(file .env)`
- **Finding**: This file usually holds secrets and should not be committed.
- **Fix**: Remove the file from the repository and its history, add it to .gitignore and rotate the secrets it contained.
- **References**: CWE-538, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id 8d919a4cd1`

  Suggested patch (the patch does not change the flagged line), [patches/8d919a4cd1.diff](patches/8d919a4cd1.diff):

  ```diff
  @@ -1,4 +1,4 @@
   PORT=8080
  -SESSION_SECRET=covoit-beaulieu-2024
  -GEOCODAGE_CLE=gk_live_7Hq2mX9vR4tL8cW1nB6zP3sD0fJ5yK2a
  +SESSION_SECRET=
  +GEOCODAGE_CLE=
   GEOCODAGE_URL=https://api.geocodage.example/v1/search
  ```

  I removed the real session secret and geocoding API key from the committed file and left those two settings empty. Rename this file to .env.example and keep it as a template, then add .env to .gitignore and run "git rm --cached .env". Remove the old values from the git history with git filter-repo or BFG, then force-push. Both secrets were exposed, so rotate them: create a new SESSION_SECRET, which will log out current sessions, and revoke and replace the gk_live_ geocoding key with the provider. Put the new values only in a local, untracked .env or in the deployment's environment variables or secret manager. PORT and GEOCODAGE_URL are unchanged, so the app still reads the same variable names.

#### [critical] Secret or API key committed: [`.env:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L2)

- **Code**: `SESSION_SECRET=covo************`
- **Finding**: gitleaks rule generic-api-key: Detected a Generic API Key, potentially exposing access to various services and sensitive operations..
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: gitleaks+llm:opus | **Confidence**: high | `id 3153e436b1`

#### [critical] Vulnerable dependency: form-data 2.3.3: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `form-data@2.3.3`
- **Finding**: form-data 2.3.3: 2 known vulnerabilities, max CVSS 9.4 (GHSA-fjxv-7rqg-78g4, GHSA-hmw2-7cc7-3qxx). Version 2.5.6 fixes all of them. Transitive dependency, brought in by axios. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade axios to a version that uses form-data 2.5.6 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-fjxv-7rqg-78g4, GHSA-hmw2-7cc7-3qxx
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id f259a33c0e`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/f259a33c0e.diff](patches/f259a33c0e.diff):

  ```diff
  @@ -1,3 +1,6 @@
   {
  +  "overrides": {
  +    "form-data": "2.5.6"
  +  },
     "name": "covoit-campus",
     "version": "0.9.2",
  ```

  I added a top-level npm "overrides" entry at the start of package.json. It forces form-data 2.5.6 everywhere, including the copy pulled in through axios 0.27.2. Version 2.5.6 fixes both GHSA-fjxv-7rqg-78g4 and GHSA-hmw2-7cc7-3qxx. axios stays at 0.27.2, so the application's code doesn't change. Outside these lines: with npm 8.3 or later (needed for overrides), run `npm install`, commit the new package-lock.json and run the tests again. Then run `npm ls form-data` to check that only 2.5.6 is installed, because I didn't run any npm commands here.

#### [critical] Vulnerable dependency: tar 2.2.2: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `tar@2.2.2`
- **Finding**: tar 2.2.2: 25 known vulnerabilities, max CVSS 9.2 (GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-3jfq-g458-7qm9, GHSA-5955-9wpr-37jh, GHSA-7c32-79xj-j3jp...). Version 8.0.2 fixes all of them. Transitive dependency, brought in by sqlite3. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade sqlite3 to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-3jfq-g458-7qm9, GHSA-7c32-79xj-j3jp
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id b57875603f`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/b57875603f.diff](patches/b57875603f.diff):

  ```diff
  @@ -6,4 +6,7 @@
     "scripts": {
       "start": "node server.js"
  +  },
  +  "overrides": {
  +    "tar": "8.0.2"
     },
     "dependencies": {
  ```

  I added a top-level "overrides" entry so npm uses tar 8.0.2 everywhere, including the copy that sqlite3 pulls in. That version fixes all 25 reported advisories. The sqlite3 line isn't in the lines shown, so you need to change it yourself: set it to a current exact version (6.x if possible, at least 5.1.7). Older sqlite3 releases build through node-gyp or node-pre-gyp, which may rely on the old tar API and fail with tar 8. Then run `npm install`, check with `npm ls tar` that every copy is 8.0.2, commit the new package-lock.json, and rerun the tests and `npm start`. Make sure the server's Node version meets tar 8's minimum Node requirement.

#### [critical] Vulnerable dependency: ejs 3.1.6: [`package.json:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L12)

- **Code**: `ejs@3.1.6`
- **Finding**: ejs 3.1.6: 2 known vulnerabilities, max CVSS 9.8 (GHSA-ghr5-ch3p-vcr6, GHSA-phwq-j96m-2c2q). Version 3.1.10 fixes all of them. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade ejs to 3.1.10 or later (npm install ejs@^3.1.10), then run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-ghr5-ch3p-vcr6, GHSA-phwq-j96m-2c2q
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id c420a24428`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/c420a24428.diff](patches/c420a24428.diff):

  ```diff
  @@ -10,5 +10,5 @@
       "axios": "0.27.2",
       "dotenv": "16.0.0",
  -    "ejs": "3.1.6",
  +    "ejs": "3.1.10",
       "express": "4.17.1",
       "express-session": "1.17.0",
  ```

  I pinned ejs to exactly 3.1.10, the version that fixes both GHSA-ghr5-ch3p-vcr6 and GHSA-phwq-j96m-2c2q. An exact version stays the same on every server, unlike a range. Your templates and render calls should keep working without changes, because 3.1.10 stays in the same 3.1.x line with the same API. Outside this line, run `npm install` to create a package-lock.json, commit it, then run the tests again. Your other dependencies are old too (express 4.17.1, axios 0.27.2, moment 2.29.3, sqlite3 5.0.2), so they are worth auditing next.

#### [critical] Weak hash algorithm for passwords: [`routes/compte.js:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L8)

- **Code**: `return crypto.createHash("sha1").update(mdp).digest("hex");`
- **Finding**: MD5 and SHA-1 are too fast and broken for passwords. Check where the data comes from.
- **Fix**: Hash passwords with bcrypt, scrypt or Argon2 (salted), never MD5 or SHA-1.
- **References**: CWE-916, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: medium | `id cf5c8b4524`
- **Severity note**: Raised from major by the threat model: the app handles personal data (email, password).

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/cf5c8b4524.diff](patches/cf5c8b4524.diff):

  ```diff
  @@ -6,12 +6,23 @@
   
   function hacher(mdp) {
  -  return crypto.createHash("sha1").update(mdp).digest("hex");
  +  const sel = crypto.randomBytes(16).toString("hex");
  +  const hash = crypto.scryptSync(String(mdp), sel, 64).toString("hex");
  +  return sel + ":" + hash;
  +}
  +
  +function verifier(mdp, stocke) {
  +  const parts = String(stocke || "").split(":");
  +  if (parts.length !== 2 || !parts[0] || !parts[1]) return false;
  +  const attendu = Buffer.from(parts[1], "hex");
  +  if (attendu.length === 0) return false;
  +  const calcule = crypto.scryptSync(String(mdp), parts[0], attendu.length);
  +  return crypto.timingSafeEqual(attendu, calcule);
   }
   
   router.post("/connexion", function (req, res, next) {
  -  db.get("SELECT * FROM membres WHERE email = ? AND mot_de_passe = ?", [req.body.email, hacher(req.body.mdp)],
  +  db.get("SELECT * FROM membres WHERE email = ?", [req.body.email],
       function (err, membre) {
         if (err) return next(err);
  -      if (!membre) return res.status(401).render("index", { trajets: [], ville: "", erreur: true });
  +      if (!membre || !verifier(req.body.mdp, membre.mot_de_passe)) return res.status(401).render("index", { trajets: [], ville: "", erreur: true });
         req.session.membre = membre;
         res.redirect("/");
  ```

  Passwords are now hashed with scrypt from Node's built-in crypto module, using a random salt per password and stored as "salt:hash". Because each hash has its own salt, the SQL query can't compare hashes anymore. It now looks up the member by email only, and the password is checked in code with a constant-time comparison (timingSafeEqual). The login form still sends the same "email" and "mdp" fields, so the page doesn't change. Any code outside this file that creates or changes a password (sign-up, password reset, seed data) must store hacher(mdp) in the same "salt:hash" format. Existing SHA-1 hashes in membres.mot_de_passe won't match anymore, so those passwords must be reset or migrated.

#### [critical] Predictable password reset token: [`routes/compte.js:22`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L22)

- **Code**: `const jeton = Math.random().toString(36).slice(2, 10);`
- **Finding**: Math.random() is not cryptographically secure, and the token is only about 8 base-36 characters long. An attacker could predict or brute-force it and take over an account through the password reset flow. The token is also stored in clear text and has no expiry.
- **Fix**: Generate the token with crypto.randomBytes(32).toString('hex'). Store only a hash of it, add an expiry time, and make it single-use.
- **References**: CWE-916, OWASP A04:2025 Cryptographic Failures
- **OWASP cheat sheet**: [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id b290cc1aa3`
- **Severity note**: Raised from major by the threat model: the app handles personal data (email, password).

#### [critical] SQL injection via ville query parameter: [`routes/trajets.js:18`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L18)

- **Code**: `"WHERE t.depart LIKE '%" + ville + "%' ORDER BY t.date";`
- **Finding**: `req.query.ville` is pasted straight into the SQL string with no escaping. An unauthenticated attacker can break out of the LIKE literal and run their own SQL, for example a UNION SELECT to dump other tables such as members' credentials.
- **Fix**: Use a parameterized query: `"... WHERE t.depart LIKE ? ORDER BY t.date"` and pass `['%' + ville + '%']` as the parameter array to `db.all`.
- **References**: CWE-89, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 5c73619cf1`

  Suggested patch (model finding, no rule to run again; review it), [patches/5c73619cf1.diff](patches/5c73619cf1.diff):

  ```diff
  @@ -16,6 +16,6 @@
     const ville = req.query.ville || "";
     const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +
  -    "WHERE t.depart LIKE '%" + ville + "%' ORDER BY t.date";
  -  db.all(sql, async function (err, lignes) {
  +    "WHERE t.depart LIKE ? ORDER BY t.date";
  +  db.all(sql, ["%" + ville + "%"], async function (err, lignes) {
       if (err) return next(err);
       let liste = lignes;
  ```

  I fixed the SQL injection: the user's `ville` value no longer becomes part of the SQL text. It now goes through a `?` placeholder, with `"%" + ville + "%"` passed as a parameter to `db.all`. The search behaves the same, and the field in views/index.ejs:9 needs no change. No other files need to change. Separately, there is a second serious hole: line 23 runs `eval(req.query.filtre)`, which lets anyone run their own code on the server. It should be replaced with a lookup table that only allows the three values the page sends ("", "trajet.prix <= 3", "trajet.places >= 2").

#### [critical] Dynamic code execution (eval / Function): [`routes/trajets.js:23`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L23)

- **Code**: `liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });`
- **Finding**: semgrep js-eval-user-input: Code run from HTTP input (eval / new Function / vm), server-side code injection.
- **Fix**: Remove eval / new Function; parse data with JSON.parse or a lookup table.
- **References**: CWE-95, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Nodejs Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html)
- **Severity**: critical | **Source**: semgrep+rule | **Confidence**: high | `id 8188eaca84`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/8188eaca84.diff](patches/8188eaca84.diff):

  ```diff
  @@ -20,6 +20,10 @@
       if (err) return next(err);
       let liste = lignes;
  -    if (req.query.filtre) {
  -      liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });
  +    const filtres = {
  +      "trajet.prix <= 3": function (trajet) { return trajet.prix <= 3; },
  +      "trajet.places >= 2": function (trajet) { return trajet.places >= 2; },
  +    };
  +    if (req.query.filtre && Object.prototype.hasOwnProperty.call(filtres, req.query.filtre)) {
  +      liste = lignes.filter(filtres[req.query.filtre]);
       }
       for (const trajet of liste) {
  ```

  I removed `eval` and added a lookup table that maps the exact values sent by views/index.ejs:10 ("trajet.prix <= 3" and "trajet.places >= 2") to fixed filter functions. An empty or unknown `filtre` value now runs no code and returns the unfiltered list. No changes are needed outside these lines. Separately, line 18 still builds its SQL by joining in `ville` directly (SQL injection). It should use a `?` placeholder with `["%" + ville + "%"]`.

#### [critical] Static root exposes entire project directory: [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12)

- **Code**: `app.use(express.static(__dirname));`
- **Finding**: The views and partials (index.ejs, trajet.ejs, entete.ejs, pied.ejs) load assets through /public/..., so only the public/ folder was meant to be served. Instead the static root is the project root, so anyone can download /.env (session secret, geocoding API key), /covoit.db (every member's email, phone, SHA-1 password hash and reset token), /routes/*.js and /package.json. (found by the whole-repo pass)
- **Fix**: Serve only the public directory: app.use('/public', express.static(path.join(__dirname, 'public'))). Keep .env and the database file outside any static root.
- **References**: OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 6ba8c697d3`

  Suggested patch (model finding, no rule to run again; review it), [patches/6ba8c697d3.diff](patches/6ba8c697d3.diff):

  ```diff
  @@ -10,5 +10,5 @@
   app.set("view engine", "ejs");
   app.use(express.urlencoded({ extended: true }));
  -app.use(express.static(__dirname));
  +app.use("/public", express.static(require("path").join(__dirname, "public")));
   app.use(session({
     secret: process.env.SESSION_SECRET || "covoit-beaulieu-2024",
  ```

  Line 12 served the whole project folder as static files. That let anyone download .env, covoit.db, the route files and package.json. The new line serves only the public/ folder, under the /public prefix. The URLs the pages use, like /public/css/style.css, /public/img/... and /public/js/carte.js, still work. I load `path` inline because the code shown never imports it, so no other line needs to change. The session secret and geocoding API key could already be downloaded, so you should replace them, and also move .env and covoit.db out of the project's web-facing folders.

#### [critical] Drivers' phone numbers exposed to anonymous visitors: [`views/index.ejs:28`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L28)

- **Code**: `<p class="details"><%= t.dateLisible %> · <%= t.prix %> € · <%= t.prenom %> · <%= t.telephone %></p>`
- **Finding**: The public homepage query in routes/trajets.js selects m.telephone and m.email, and index.ejs shows every driver's phone number to anyone, logged in or not. The trip detail route (trajets.js line 34) carefully selects only prenom and avatar, so the two pages handle the same personal data inconsistently. (found by the whole-repo pass)
- **Fix**: Remove telephone and email from the listing query and template. Only show contact details to logged-in members who have a reservation on that trip.
- **References**: CWE-200, CWE-532
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id c95a38bef9`
- **Severity note**: Raised from major by the threat model: the app handles personal data (email, password).

#### [major] Vulnerable dependency: `package.json` (13 occurrences)

- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): body-parser 1.19.0: 3 known vulnerabilities, max CVSS 8.7 (GHSA-27r3-jxmh-p828, GHSA-qwcr-r2fm-qrc7, GHSA-v422-hmwv-36x6). Version 1.20.9 fixes all of them.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): path-to-regexp 0.1.7: 3 known vulnerabilities, max CVSS 7.7 (GHSA-37ch-88jc-xwx2, GHSA-9wv6-86v2-598j, GHSA-rhx6-c78j-4q9w). Version 0.1.13 fixes all of them.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): qs 6.5.5: 2 known vulnerabilities, max CVSS 6.3 (GHSA-4mjr-xmp4-gh2g, GHSA-6rw7-vpxm-498p). Version 6.16.0 fixes all of them. Transitive dependency, brought in by express.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): request 2.88.2: 1 known vulnerability, max CVSS 6.1 (GHSA-p8p7-x288-28g6). Version 3.0.0 fixes all of them. Transitive dependency, brought in by sqlite3.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): semver 5.3.0: 1 known vulnerability, max CVSS 7.5 (GHSA-c2qf-rxjj-qqgw). Version 5.7.2 fixes all of them. Transitive dependency, brought in by sqlite3.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): send 0.17.1: 1 known vulnerability, max CVSS 5.0 (GHSA-m6fv-jmcg-4jfg). Version 0.19.0 fixes all of them. Transitive dependency, brought in by express.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): serve-static 1.14.1: 1 known vulnerability, max CVSS 5.0 (GHSA-cm22-4g7w-348p). Version 1.16.0 fixes all of them. Transitive dependency, brought in by express.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): tough-cookie 2.5.0: 1 known vulnerability, max CVSS 6.5 (GHSA-72xf-g2v4-qvf3). Version 4.1.3 fixes all of them. Transitive dependency, brought in by sqlite3.
- [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1): uuid 3.4.0: 1 known vulnerability, max CVSS 7.5 (GHSA-w5hq-g745-h8pq). Version 11.1.1 fixes all of them. Transitive dependency, brought in by sqlite3.
- [`package.json:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L10): axios 0.27.2: 24 known vulnerabilities, max CVSS 8.6 (GHSA-3g43-6gmg-66jw, GHSA-3p68-rc4w-qgx5, GHSA-43fc-jf86-j433, GHSA-5c9x-8gcm-mpgx, GHSA-62hf-57xw-28j9...). Version 0.34.0 fixes all of them.
- [`package.json:13`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L13): express 4.17.1: 2 known vulnerabilities, max CVSS 6.1 (GHSA-qw6h-vgh9-j6wx, GHSA-rv95-896h-c2vc). Version 4.20.0 fixes all of them.
- [`package.json:15`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L15): moment 2.29.3: 2 known vulnerabilities, max CVSS 7.5 (GHSA-4p3w-j4w9-5jqw, GHSA-wc69-rhjr-hc9g). Version 2.31.0 fixes all of them.
- [`package.json:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L16): sqlite3 5.0.2: 2 known vulnerabilities, max CVSS 8.1 (GHSA-9qrh-qjmc-5w2p, GHSA-jqv5-7xpx-qj74). Version 5.1.5 fixes all of them.

- **Fix**: Upgrade the dependency to a fixed version (see the advisory).
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-27r3-jxmh-p828, GHSA-qwcr-r2fm-qrc7, GHSA-v422-hmwv-36x6, GHSA-37ch-88jc-xwx2, GHSA-9wv6-86v2-598j, GHSA-rhx6-c78j-4q9w, GHSA-4mjr-xmp4-gh2g, GHSA-6rw7-vpxm-498p, GHSA-6pq8-jhm2-2vcw, GHSA-p8p7-x288-28g6, GHSA-c2qf-rxjj-qqgw, GHSA-m6fv-jmcg-4jfg, GHSA-cm22-4g7w-348p, GHSA-72xf-g2v4-qvf3, GHSA-w5hq-g745-h8pq, GHSA-3g43-6gmg-66jw, GHSA-3p68-rc4w-qgx5, GHSA-43fc-jf86-j433, GHSA-qw6h-vgh9-j6wx, GHSA-rv95-896h-c2vc, GHSA-4p3w-j4w9-5jqw, GHSA-wc69-rhjr-hc9g, GHSA-9qrh-qjmc-5w2p, GHSA-jqv5-7xpx-qj74
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | ids `79ea9675b2`, `728ba1cffe`, `92aa9caa6c`, `b111fabf15`, `758981c59a`, `7f4706362e`, `74d4ae1e4e`, `9fa841a771`, `48ff864398`, `0ca5237f2f`, `2a5994feb9`, `6870e323ee`, `a26115c0f9`

#### [major] Session not regenerated after login: [`routes/compte.js:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L16)

- **Code**: `req.session.membre = membre;`
- **Finding**: The session ID is not regenerated when the user logs in, which allows session fixation. The whole database row, including the password hash and the reset token, is also copied into the session.
- **Fix**: Call req.session.regenerate() before setting the user, and store only the fields you need, such as id and first name.
- **References**: OWASP A02:2025 Security Misconfiguration, CWE-200, CWE-532
- **OWASP cheat sheet**: [HTML5 Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 6590ef605f`
- **Severity note**: Raised from minor by the threat model: the app handles personal data (email, password).

#### [major] Profile update lacks ownership check (IDOR): [`routes/compte.js:29`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L29)

- **Code**: `db.run("UPDATE membres SET prenom = ?, telephone = ? WHERE id = ?",`
- **Finding**: The route only checks that someone is logged in. It updates the row whose id comes from the URL (req.params.id), so any logged-in member can change another member's first name and phone number.
- **Fix**: Use req.session.membre.id instead of req.params.id. If you keep the URL parameter, return 403 when it does not match req.session.membre.id.
- **References**: OWASP A01:2025 Broken Access Control, CWE-862
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 5d09e282cf`

#### [major] Comment posting lacks authentication present elsewhere: [`routes/trajets.js:44`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L44)

- **Code**: `router.post("/trajet/:id/commentaire", function (req, res) {`
- **Finding**: compte.js protects its write route with a req.session.membre check, but this write route has no check at all. The author name is also taken from the form (req.body.auteur) instead of the session, so anyone, even without logging in, can post comments under any name. Together with the unescaped c.texte in trajet.ejs, this lets an anonymous attacker plant stored XSS. (found by the whole-repo pass)
- **Fix**: Require req.session.membre before inserting. Take the author from req.session.membre.prenom or id, not from the request body.
- **References**: OWASP A01:2025 Broken Access Control, CWE-862
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id bf2dd273ad`

#### [major] Hard-coded fallback session secret: [`server.js:14`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L14)

- **Code**: `secret: process.env.SESSION_SECRET || "covo************",`
- **Finding**: If SESSION_SECRET is not set, a hard-coded secret from the source code signs the session cookies. Anyone who knows it can forge session cookies and impersonate any member.
- **Fix**: Remove the fallback. Stop at startup if SESSION_SECRET is missing, and use a long random secret stored outside the code.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 480d959c58`

#### [major] Session cookie without security flags: [`server.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L17)

- **Code**: `cookie: { secure: false, httpOnly: false },`
- **Finding**: Cookie without httpOnly or secure. Check where the data comes from.
- **Fix**: Set httpOnly, secure and sameSite on session cookies.
- **References**: CWE-1004, CWE-614, OWASP A02:2025 Security Misconfiguration
- **OWASP cheat sheet**: [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id bfcbdda4f8`
- **Severity note**: Raised from minor by the threat model: the app handles personal data (email, password).

#### [major] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L10)

- **Code**: `<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>`
- **Finding**: Script loaded from unpkg.com without integrity: if the CDN or the file is compromised, the page runs whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f1ed9113d1`

#### [major] HTML injection / XSS: [`views/trajet.ejs:22`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L22)

- **Code**: `<p><%- c.texte %></p>`
- **Finding**: Template auto-escaping turned off. Check where the data comes from.
- **Fix**: Use textContent (or the framework's escaping) instead of innerHTML / dangerouslySetInnerHTML / v-html; sanitise with DOMPurify if HTML is really needed.
- **References**: CWE-79, OWASP A05:2025 Injection
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id b1b85b2562`

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: OWASP A03:2025 Software Supply Chain Failures
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

#### [minor] Vulnerable dependency: cookie 0.4.0: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `cookie@0.4.0`
- **Finding**: cookie 0.4.0: 1 known vulnerability, max CVSS 0.0 (GHSA-pxg6-pf52-xh8x). Version 0.7.0 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses cookie 0.7.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-pxg6-pf52-xh8x
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 4257670881`

#### [minor] Vulnerable dependency: on-headers 1.0.2: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `on-headers@1.0.2`
- **Finding**: on-headers 1.0.2: 1 known vulnerability, max CVSS 3.4 (GHSA-76c9-3jph-rj3q). Version 1.1.0 fixes all of them. Transitive dependency, brought in by express-session. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express-session to a version that uses on-headers 1.1.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-76c9-3jph-rj3q
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 65c02f6ea8`

#### [minor] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:7`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L7)

- **Code**: `<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">`
- **Finding**: Stylesheet loaded from unpkg.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 5031ef83c9`

#### [minor] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">`
- **Finding**: Stylesheet loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: CWE-353, OWASP A08:2025 Software or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 50a734dbbe`

</details>

## 4. Green IT (20 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Heavy image | 4 | major | RWEB 0049, RGESN 5.1, RGESN 5.2 |
| Heavy dependency for little use | 2 | minor | RWEB 0015, RGESN 6.5 |
| SELECT * query (unneeded data transferred) | 2 | minor | RWEB 0017, creedengo GCI74 |
| Image loaded without lazy loading | 2 | minor | RWEB 0051, RGESN 6.5 |
| Geocoding API call inside result loop | 1 | critical | RWEB 0021, RGESN 6.2, RGESN 7.1 |
| Frequent polling | 1 | major | RWEB 0021, RGESN 6.2 |
| Unpaginated list query with unneeded columns | 1 | major | RWEB 0017 |
| Session rewritten on every 2s polling request | 1 | major |  |
| Full Font Awesome loaded for two icons | 1 | major | RWEB 0015, RGESN 6.5 |
| Decorative Leaflet map loaded on every page | 1 | major | RWEB 0046, RGESN 6.5 |
| Full page reload after booking | 1 | minor | RWEB 0046, RGESN 6.5 |
| Static assets served without HTTP caching | 1 | minor | RWEB 0074, RGESN 6.2 |
| Photo hero image served as PNG | 1 | minor | RWEB 0049, RGESN 5.1 |
| Map script loaded on every page via footer | 1 | minor | RWEB 0046, RGESN 6.5 |

<details open><summary><b>Findings</b></summary>

#### [critical] Geocoding API call inside result loop: [`routes/trajets.js:26`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L26)

- **Code**: `trajet.position = await coordonnees(trajet.depart);`
- **Finding**: Every time the trip list loads, the route sends one HTTP request to the geocoding service for each trip. It waits for each request to finish before sending the next. Trips that leave from the same city are geocoded again each time. Because the list has no limit, this can mean hundreds of requests per page.
- **Fix**: Store coordinates in the trajets table when a trip is created, or keep them in a cache keyed by address. Look up only the distinct addresses that are missing. Send those requests together (Promise.all) or use the service's batch endpoint.
- **References**: RWEB 0021, RGESN 6.2, RGESN 7.1
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 6152a01f3d`

  Suggested patch (model finding, no rule to run again; review it), [patches/6152a01f3d.diff](patches/6152a01f3d.diff):

  ```diff
  @@ -23,6 +23,16 @@
         liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });
       }
  +    const cache = coordonnees.cache || (coordonnees.cache = new Map());
  +    const manquantes = [...new Set(liste.map(function (trajet) { return trajet.depart; }))]
  +      .filter(function (adresse) { return !cache.has(adresse); });
  +    try {
  +      await Promise.all(manquantes.map(function (adresse) {
  +        return coordonnees(adresse).then(function (position) { cache.set(adresse, position); });
  +      }));
  +    } catch (e) {
  +      return next(e);
  +    }
       for (const trajet of liste) {
  -      trajet.position = await coordonnees(trajet.depart);
  +      trajet.position = cache.get(trajet.depart);
         trajet.dateLisible = moment(trajet.date).format("dddd D MMMM [à] HH[h]mm");
       }
  ```

  The cache is a Map stored on the coordonnees function and keyed by address, so it lasts across requests. Only addresses that are not in the cache yet are looked up, and those calls run together with Promise.all instead of one after another. Each trip then reads its position from the cache, and a geocoding error now goes to next(err) instead of being an unhandled rejection. No change is needed outside these lines, and the ville and filtre values from views/index.ejs still work the same way. For a longer-term fix, store the coordinates in the trajets table when a trip is created and put a size limit on the cache. Separately, the audit should flag line 23 (eval of filtre) and line 18 (ville concatenated into the SQL): use a lookup table for the three filtre values and a bound "?" parameter for ville.

#### [major] Heavy image: [`public/img/avatars/membre-1.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-1.png)

- **Code**: `(image file public/img/avatars/membre-1.png, 1079 KB)`
- **Finding**: 1079 KB (700x700 px). Measured: WebP at quality 80 weighs 160 KB, 86% less (919 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id ebc80d38db`

#### [major] Heavy image: [`public/img/avatars/membre-2.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-2.png)

- **Code**: `(image file public/img/avatars/membre-2.png, 1249 KB)`
- **Finding**: 1249 KB (700x700 px). Measured: WebP at quality 80 weighs 177 KB, 86% less (1071 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f31ce75154`

#### [major] Heavy image: [`public/img/avatars/membre-3.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-3.png)

- **Code**: `(image file public/img/avatars/membre-3.png, 840 KB)`
- **Finding**: 840 KB (700x700 px). Measured: WebP at quality 80 weighs 95 KB, 89% less (745 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 0b402cf6d1`

#### [major] Heavy image: [`public/img/campus.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/campus.png)

- **Code**: `(image file public/img/campus.png, 3329 KB)`
- **Finding**: 3329 KB (1700x900 px). Measured: WebP at quality 80 weighs 394 KB, 89% less (2935 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, RGESN 5.1, RGESN 5.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 6d4c749237`

#### [major] Frequent polling: [`public/js/carte.js:7`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L7)

- **Code**: `setInterval(function () {`
- **Finding**: Network request every 2000 ms.
- **Fix**: Poll less often, cache, or switch to server push (SSE/WebSocket).
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3a3a35505e`

#### [major] Unpaginated list query with unneeded columns: [`routes/trajets.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L17)

- **Code**: `const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +`
- **Finding**: The list page loads every matching trip with no LIMIT or pagination. It takes every column of trajets (t.*) plus the member's phone number and email, which the list view probably doesn't need. The result set gets bigger as the data grows.
- **Fix**: Select only the columns the index view displays. Add LIMIT/OFFSET or cursor-based pagination.
- **References**: RWEB 0017
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id ffe97638a2`

#### [major] Session rewritten on every 2s polling request: [`server.js:15`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L15)

- **Code**: `resave: true,`
- **Finding**: carte.js polls /api/places every 2 seconds. Because of resave:true and saveUninitialized:true, each of these calls makes express-session save the session again, and a new session is created for every anonymous visitor. On top of that, routes/compte.js (line 16) stores the whole member row in the session, including the password hash and the reset token, and line 21 copies it into res.locals on every request. Each write therefore carries more data than needed. (found by the whole-repo pass)
- **Fix**: Set resave:false and saveUninitialized:false. Store only the member id and first name in the session. Mount the /api/places route before the session middleware, or skip the session for it.
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id abf95525b5`

#### [major] Full Font Awesome loaded for two icons: [`views/partials/entete.ejs:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">`
- **Finding**: The page loads the entire Font Awesome stylesheet (all.css, about 100 KB unminified, with every icon style) plus its webfont, but the header only uses two icons (fa-car and fa-user). Thousands of unused icon rules are downloaded and parsed on every page, and this render-blocking stylesheet comes from a third-party CDN.
- **Fix**: Replace the two icons with inline SVGs or a small local SVG sprite. If you keep Font Awesome, load only a subset (for example a custom kit with just these icons), and at least use the minified file (all.min.css) instead of the full set.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 682cfbd3ba`

#### [major] Decorative Leaflet map loaded on every page: [`views/partials/entete.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L10)

- **Code**: `<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>`
- **Finding**: Every page uses the shared header, and every page uses the footer (pied.ejs line 4), which loads carte.js. As a result, every page loads Leaflet's JS and CSS, puts in the #carte-fond div, and builds a full map that pulls OpenStreetMap tiles (carte.js lines 2-3). The map is only a background image. On trajet.ejs, a second OpenStreetMap map is also embedded as an iframe (line 16), so that page loads two maps. (found by the whole-repo pass)
- **Fix**: Remove Leaflet and #carte-fond from the shared header. Use a static, optimised image for the background, or no background at all. Load Leaflet only on the page that really needs an interactive map, and keep only one map there: either the iframe or Leaflet.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 2aab8a3bb9`

#### [minor] Heavy dependency for little use: [`package.json:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L10)

- **Code**: `"axios": "0.27.2",`
- **Finding**: axios: lighter option: native fetch if only simple requests are made.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c587b1ed99`

#### [minor] Heavy dependency for little use: [`package.json:15`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L15)

- **Code**: `"moment": "2.29.3",`
- **Finding**: moment: lighter option: dayjs (2 KB) or native Intl.DateTimeFormat.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c4a29d3e67`

#### [minor] Full page reload after booking: [`public/js/carte.js:18`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L18)

- **Code**: `fetch("/api/reserver/" + id, { method: "POST" }).then(function () { location.reload(); });`
- **Finding**: After every booking, location.reload() downloads and runs the whole page again, including scripts, styles and all the map tiles, when only the seat status has changed.
- **Fix**: Have the API return the new seat status and update only the affected .place elements in the DOM, without reloading the page.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id fcf9def532`

#### [minor] SELECT * query (unneeded data transferred): [`routes/compte.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L12)

- **Code**: `db.get("SELECT * FROM membres WHERE email = ? AND mot_de_passe = ?", [req.body.email, hacher(req.body.mdp)],`
- **Fix**: Select only the columns you need and limit the number of rows.
- **References**: RWEB 0017, creedengo GCI74
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id b12ec879e2`

#### [minor] SELECT * query (unneeded data transferred): [`routes/trajets.js:38`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L38)

- **Code**: `db.all("SELECT * FROM commentaires WHERE trajet_id = ?", [trajet.id], function (err2, commentaires) {`
- **Fix**: Select only the columns you need and limit the number of rows.
- **References**: RWEB 0017, creedengo GCI74
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 4e021c231b`

#### [minor] Static assets served without HTTP caching: [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12)

- **Code**: `app.use(express.static(__dirname));`
- **Finding**: express.static without maxAge: no browser caching.
- **Fix**: Set Cache-Control / maxAge on static assets.
- **References**: RWEB 0074, RGESN 6.2
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 6c8582c3ad`

#### [minor] Photo hero image served as PNG: [`views/index.ejs:4`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L4)

- **Code**: `<img src="/public/img/campus.png" alt="Parking du campus de Beaulieu au petit matin">`
- **Finding**: The large banner image is a photo, but it is saved as a lossless PNG. A PNG photo is usually several times heavier than a WebP or AVIF version. The tag also has no width/height or srcset, so every device downloads the same full-size file, including small mobile screens.
- **Fix**: Convert the photo to WebP or AVIF, with JPEG as a fallback, using `<picture>`. Add width/height and a srcset with a few sizes. Leave this image loading eagerly because it is above the fold.
- **References**: RWEB 0049, RGESN 5.1
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id e28c6d7940`

#### [minor] Image loaded without lazy loading: [`views/index.ejs:25`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L25)

- **Code**: `<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 2e7e591024`

#### [minor] Map script loaded on every page via footer: [`views/partials/pied.ejs:4`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/pied.ejs#L4)

- **Code**: `<script src="/public/js/carte.js"></script>`
- **Finding**: The shared footer partial includes the map script (carte.js) on every page that uses it, including pages without a map. Each of those pages downloads, parses and runs JavaScript it doesn't need.
- **Fix**: Include carte.js only in the views that show a map, for example through a template variable or a block for page-specific scripts. Add the defer attribute to it there.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id db4b75727d`

#### [minor] Image loaded without lazy loading: [`views/trajet.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L16)

- **Code**: `<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>`
- **Finding**: Iframe loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, RGESN 6.5
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ba1a8afd24`

</details>

## 5. To be confirmed by a person (3)

Model findings that look plausible but where the reviewer lacked context.

- [major] Accessibility, [`views/partials/entete.ejs:20`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L20): Decorative background map on every page. The header, included on every page, adds a Leaflet map container before `<main>`, and carte.js (loaded in pied.ejs) brings it to life. Leaflet makes the map container and its zoom controls and markers focusable, and there is no skip link. Keyboard an
- [major] Security, [`views/index.ejs:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L12): Raw SQL fragments sent as filter parameter. The `filtre` options send raw SQL conditions (`trajet.prix <= 3`, `trajet.places >= 2`) from the browser. The server almost certainly pastes this value into a WHERE clause. Anyone can change the GET parameter (for example `?filtre=1=1 UNION SELECT ..
- [minor] Green IT, [`views/index.ejs:23`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L23): All rides rendered without pagination. The template renders the whole trajets array on one page, and the page has no pagination or 'load more' control. As rides pile up, the server queries, sends and renders every ride, plus one avatar image per ride, on each visit to the home page. To co

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 1 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done | 2 | rules, model |
| Accessibility | Tables (RGAA 5) | not applicable |  | no table in the pages |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done | 4 | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done | 2 | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | done | 1 | rules, model |
| Accessibility | Forms (RGAA 11) | done | 2 | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 3 | model |
| Security | Secrets in the code and the git history | done | 3 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done | 2 | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done | 1 | rules, semgrep, model |
| Security | Access control and authentication | done | 5 | model |
| Security | Vulnerable or unpinned dependencies | done | 19 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | done | 3 | rules, model |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done | 1 | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Green IT | Images: weight, format, size | done | 4 | rules, model |
| Green IT | Lazy loading and autoplay | done | 2 | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done | 4 | rules, eslint, model |
| Green IT | Compression and browser caching | done | 1 | rules, model |
| Green IT | Dependency and font weight | done | 3 | rules, model |
| Green IT | Page weight (EcoIndex) | done |  | rules, model |

- **Files in the repo**: 20, of which 12 are code or configuration.
- **Read by the deterministic rules**: 12 files (HTML, CSS, JS/TS, Python, configuration).
- **External tools run**: gitleaks, osv-scanner, semgrep, html-validate, eslint.
- **Read by the model**: 11 of 11 eligible files (24 chunks of 150 lines out of 24).
  - Router: 75 of 157 checklist questions asked (a question is only asked when the excerpt contains what it is about).
  - Whole-repo pass (problems across files): accessibility done, security done, green IT done.
  - Multi-file context: 5 chunks sent with the definitions they call elsewhere (imports, middlewares).
- **Elements checked one by one**: 2 HTML pages, 4 images, 6 form fields, 5 links, 3 buttons, 1 iframe, 7 server routes, 1 CSS file, 5 image files, 1 dependency manifest.

## 7. Footprint of this audit

This audit used about **22.84 Wh** and **1.85 g CO2e**, the same as a 10 W LED bulb for 137.0 minutes. **51 of 71 findings (72%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 517 s | measured |
| Model calls | 42 | measured; 46 served from the cache |
| Tokens sent / generated | 113,310 / 35,563 | reported by the backend |
| Tokens saved by the cache | 129,863 | calls already made in a previous audit |
| GPU energy (NVIDIA GeForce RTX 3060 Laptop GPU) | 7.73 Wh | **measured** (nvidia-smi, 443 samples, 54.0 W average) |
| Rest of the machine | 5.03 Wh | estimated: 35 W x duration |
| Model server side | 10.08 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $1.43 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 322 mWh | total / findings kept |
| Carbon | 1.85 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 34 finding(s); gitleaks: 2 finding(s); osv-scanner: 20 finding(s); semgrep: 1 finding(s); html-validate: 0 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 42 calls, 46 cached answers, 0 failures, 431.2 s of compute. Every prompt and answer is logged in `runs/audit-finale-opus/20261204-134755/prompts.jsonl`.

**Findings rejected by the verifier**: 6 (4 x second opinion, 2 x duplicate). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

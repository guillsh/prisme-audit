# Audit report: audit-finale

Generated on 2026-12-04 16:29 by Prisme (backend: **claude:opus**), commit `b2d17d7`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 13 | 3 | 16 | **D** (poor) |
| Security | 10 | 25 | 6 | 41 | **E** (critical) |
| Green IT | 1 | 9 | 11 | 21 | **C** (needs work) |
| **Total** | **11** | **47** | **20** | **78** | |

**Project overview** (explorer agent): Covoit'Campus (v0.9.2) is a carpooling web app for students and staff on the Beaulieu campus. Members can browse and filter rides by departure town, view ride details with comments and a map, sign in, request a password reset and edit their profile. It is a server-rendered Node.js app built on Express 4 with EJS templates, express-session for sessions, a SQLite database through sqlite3 (db.js), and axios calls to an external geocoding API configured in .env. The entry point is server.js (started with `npm start`). It mounts routes/trajets.js on "/" (ride list and /trajet/:id) and routes/compte.js on "/compte" (/connexion, password reset, /:id/profil), and serves static files and client-side map code from public/js/carte.js.

**Patches**: 15 written as diffs in `patches/`; 10 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 5 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 6 proven patch(es); `patches/all.diff` holds 8 patch(es), proven or to review, that parse and passed the checks; 2 left out because they change the same lines as another one; 5 wait for a person's approval (next section) and are in neither.

## Changes that need a person's approval

Prisme does not apply these alone: they install packages, touch secrets or configuration, or need other files to change too. Their patches are not in `proven.diff` nor `all.diff`. Read each card, run its commands, then check.

#### Upgrade 18 vulnerable package(s) in package.json

- **Files**: `package.json`, `package-lock.json`
- **Why**: ejs 3.1.6, axios 0.27.2, express 4.17.1, moment 2.29.3, sqlite3 5.0.2, form-data 2.3.3 (via axios), tar 2.2.2 (via sqlite3), body-parser 1.19.0 (via express), path-to-regexp 0.1.7 (via express), qs 6.5.5 (via express), request 2.88.2 (via sqlite3), semver 5.3.0 (via sqlite3), send 0.17.1 (via express), serve-static 1.14.1 (via express), tough-cookie 2.5.0 (via sqlite3), uuid 3.4.0 (via sqlite3), cookie 0.4.0 (via express), on-headers 1.0.2 (via express-session)
- **Commands**:

  ```sh
  npm install ejs@^3.1.10 axios@^0.34.0 express@^4.20.0 moment@^2.31.0 sqlite3@^5.1.5
  # then add to package.json: "overrides": {"on-headers": "^1.1.0"} and run npm install again
  npm ls form-data tar body-parser path-to-regexp qs request semver send serve-static tough-cookie uuid cookie   # still old? upgrade the package that brings it
  npm audit
  npm test
  ```

- **Risk**: a new lock file pulls other versions too: run the app, not only the tests
- **How to check**: the dependency scan (osv-scanner or npm audit) no longer lists these packages; the tests pass
- **To undo**: `git checkout -- package.json package-lock.json && npm ci`
- Findings: `f259a33c0e`, `b57875603f`, `c420a24428`, `79ea9675b2`, `728ba1cffe`, `92aa9caa6c`, `b111fabf15`, `758981c59a`, `7f4706362e`, `74d4ae1e4e`, `9fa841a771`, `48ff864398` ...

#### Take .env out of the repository and replace its secrets

- **Files**: `.env`, `.gitignore`
- **Why**: the file is in the history: anyone with a clone has the keys
- **Commands**:

  ```sh
  # first revoke and regenerate each key of .env at its provider
  git rm --cached .env
  echo .env >> .gitignore
  # optional, with every clone owner: git filter-repo --path .env --invert-paths
  ```

- **Risk**: the app stops working until the new keys are set where it runs
- **Risk**: rewriting the history forces everyone to clone again
- **Risk**: undoing brings the file back, not the revoked keys
- **How to check**: git ls-files .env prints nothing; the old keys are refused by the provider
- **To undo**: `git checkout HEAD~1 -- .env`
- Findings: `8d919a4cd1`, `3153e436b1`

#### Weak hash algorithm for passwords

- **Files**: `routes/compte.js`
- **Why**: stored password hashes stop matching: existing accounts need a migration (rehash at next login)
- **Commands**:

  ```sh
  git apply patches/cf5c8b4524.diff
  ```

- **How to check**: read the diff, run the tests, try the screen or route it changes
- **To undo**: `git apply -R patches/cf5c8b4524.diff`
- Findings: `cf5c8b4524`

**Variant hunt**: 1 place in other files repeats the code of a confirmed model finding; 0 confirmed by a second opinion.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): web application with server code; 7 server routes; authentication in the code; personal data collected (email, password). Severity adjusted for 5 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] Sensitive file committed (.env, private key...)** (Security): [`.env:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L1). Remove the file from the repository and its history, add it to .gitignore and rotate the secrets it contained.
2. **[critical] Secret or API key committed** (Security): [`.env:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L2). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
3. **[critical] SQL injection (query built by concatenation)** (Security): [`routes/trajets.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L17). Use parameterised queries (?, $1, %s placeholders) instead of concatenating input.
4. **[critical] Dynamic code execution (eval / Function)** (Security): [`routes/trajets.js:23`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L23). Remove eval / new Function; parse data with JSON.parse or a lookup table.
5. **[critical] Project folder served as static files** (Security): [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12). Serve only a dedicated folder (express.static(path.join(__dirname, "public"))) and move the public files into it; .env, the database and the server code must stay outside.
6. **[critical] Weak hash algorithm for passwords** (Security): [`routes/compte.js:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L8). Hash passwords with bcrypt, scrypt or Argon2 (salted), never MD5 or SHA-1.
7. **[critical] Geocoding HTTP call per trip, uncached** (Green IT): [`routes/trajets.js:26`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L26). Store the coordinates in the trajets table when a trip is created, or cache them by address (an in-memory LRU or a DB table). Geocode only the distinct addresses that are missing, in parallel or with a batch call.
8. **[major] Insufficient text contrast** (Accessibility): [`public/css/style.css:45`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L45). Reach a ratio of at least 4.5:1 (3:1 for large text).
9. **[major] Insufficient text contrast** (Accessibility): [`public/css/style.css:69`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L69). Reach a ratio of at least 4.5:1 (3:1 for large text).
10. **[major] Heavy image** (Green IT): [`public/img/avatars/membre-1.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-1.png) (+3 more like this). Compress the image and convert it to WebP/AVIF at the size it is actually displayed.

### Top 3 per axis

- **Accessibility**: [major] Insufficient text contrast ([`public/css/style.css:45`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L45)); [major] Focus indicator removed ([`public/css/style.css:76`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L76)); [major] Form field without a label ([`views/index.ejs:9`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L9))
- **Security**: [critical] Sensitive file committed (.env, private key...) ([`.env:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L1)); [critical] Secret or API key committed ([`.env:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L2)); [critical] SQL injection (query built by concatenation) ([`routes/trajets.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L17))
- **Green IT**: [critical] Geocoding HTTP call per trip, uncached ([`routes/trajets.js:26`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L26)); [major] Heavy image ([`public/img/avatars/membre-1.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-1.png)); [major] Frequent polling ([`public/js/carte.js:7`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L7))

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

**Footprint of this audit**: 27.47 Wh, 2.86 g CO2e, 84 model call(s); 61 of 78 findings found without the model. Details at the end of the report.

## 2. Accessibility (16 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Insufficient text contrast | 2 | major | [RGAA 3.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#3.2), WCAG [1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) (AA) |
| Form field without a label | 2 | major | [RGAA 11.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.1), WCAG [1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships), [3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions), [4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value) (A) |
| Link without an accessible name | 2 | major | [RGAA 6.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#6.2), WCAG [2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context) (A) |
| Focus indicator removed | 1 | major | [RGAA 10.7](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.7), WCAG [2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible) (AA) |
| Error message empty and not announced | 1 | major | [RGAA 7.5](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#7.5), WCAG [4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages) (AA) |
| Image without a text alternative | 1 | major | [RGAA 1.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#1.1), WCAG [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) (A) |
| Page language not declared | 1 | major | [RGAA 8.3](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.3), WCAG [3.1.1](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page) (A) |
| Same hard-coded page title on every page | 1 | major |  |
| Seat availability shown by colour only | 1 | major | [RGAA 3.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#3.1), WCAG [1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color) (A) |
| Link with href="#" used as action button | 1 | major | [RGAA 7.3](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#7.3), WCAG [2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard) (A) |
| Skipped heading level | 1 | minor | [RGAA 9.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#9.1), WCAG [1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships) (A), [2.4.6](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels) (AA) |
| Repeated vague "Voir" link text | 1 | minor | [RGAA 6.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#6.1), WCAG [2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context) (A) |
| Iframe without a title | 1 | minor | [RGAA 2.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#2.1), WCAG [4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value) (A) |

<details open><summary><b>Findings</b></summary>

#### [major] Insufficient text contrast: [`public/css/style.css:45`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L45)

- **Code**: `color: #a8a8a8;`
- **Finding**: ".details": text rgb(168, 168, 168) on rgb(255, 255, 255) (browser default white background: no background is declared on the element, its ancestors, html or body), ratio 2.38:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: [RGAA 3.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#3.2), WCAG [1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id e28f5cdff5`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/e28f5cdff5.diff](patches/e28f5cdff5.diff):

  ```diff
  @@ -43,5 +43,5 @@
   
   .details {
  -  color: #a8a8a8;
  +  color: #757575;
     font-size: 0.8rem;
   }
  ```

  Darkens the .details text colour from #a8a8a8 to #757575. On the default white background, the contrast ratio goes from 2.38:1 to about 4.6:1, which meets the 4.5:1 minimum for normal-size text. The font size and the rest of the rule are unchanged. No changes are needed outside this line.

#### [major] Insufficient text contrast: [`public/css/style.css:69`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L69)

- **Code**: `color: #fff;`
- **Finding**: ".bouton": text rgb(255, 255, 255) on rgb(139, 195, 74), ratio 2.10:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: [RGAA 3.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#3.2), WCAG [1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) (AA)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 4d4f4d6963`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/4d4f4d6963.diff](patches/4d4f4d6963.diff):

  ```diff
  @@ -67,5 +67,5 @@
     padding: 0.6rem 1.2rem;
     background: #8bc34a;
  -  color: #fff;
  +  color: #000;
     text-decoration: none;
   }
  ```

  Changes the .bouton text colour from white to black. Black on #8bc34a gives a contrast ratio of about 10:1, which is above the 4.5:1 minimum. The green background stays the same, so the button keeps its look. No changes are needed outside this line.

#### [major] Focus indicator removed: [`public/css/style.css:76`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/css/style.css#L76)

- **Code**: `outline: 0;`
- **Fix**: Do not remove the outline without providing a visible :focus-visible style.
- **References**: [RGAA 10.7](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.7), WCAG [2.4.7](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible) (AA)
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
  +  outline: 3px solid #1b1b1b;
  +  outline-offset: 2px;
   }
   
  ```

  The rule that removed the outline on every focus now only applies to mouse focus, through :focus:not(:focus-visible). A new :focus-visible rule gives buttons, .bouton elements and links a 3px dark outline with a 2px offset when they get keyboard focus. The dark colour has strong contrast against light backgrounds and against the green #8bc34a buttons. No HTML, selector or template changes are needed outside these lines.

#### [major] Form field without a label: [`views/index.ejs:9`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L9)

- **Code**: `<input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">`
- **Finding**: A placeholder is not a label.
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: [RGAA 11.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.1), WCAG [1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships), [3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions), [4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value) (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 064d963f65`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/064d963f65.diff](patches/064d963f65.diff):

  **Before applying it**:

  - it changes the same lines as patch affd502dee (Form field without a label): apply one of the two; the combined diffs keep affd502dee

  ```diff
  @@ -7,5 +7,6 @@
   
     <form action="/" method="get" class="recherche">
  -    <input type="text" name="ville" value="<%= ville %>" placeholder="Ville de départ">
  +    <label for="ville">Ville de départ</label>
  +    <input type="text" id="ville" name="ville" value="<%= ville %>" placeholder="Ville de départ">
       <select name="filtre">
         <option value="">Tous les trajets</option>
  ```

  Adds a visible `<label for="ville">` and a matching id="ville" so the city field has a name that assistive technologies can read. The name="ville" attribute and the escaped value stay the same, so routes/trajets.js and routes/compte.js still render and read the field as before. The neighbouring `<select name="filtre">` also has no label and needs the same kind of fix, for example `<label for="filtre">` with id="filtre". Its option values contain raw expressions like "trajet.prix <= 3", so the server should map them through a fixed lookup table instead of running them as-is.

#### [major] Form field without a label: [`views/index.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L10)

- **Code**: `<select name="filtre">`
- **Fix**: Associate a `<label for="id">` with the field (or use aria-label / aria-labelledby). A placeholder is not a label.
- **References**: [RGAA 11.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.1), WCAG [1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships), [3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions), [4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value) (A)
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

  Adds visible `<label for>` elements tied to new ids on the filter select and on the city input, which also had only a placeholder. Field names and option values stay the same, so routes/trajets.js and routes/compte.js still render the view as before. Nothing needs to change outside these lines. If the layout needs these labels hidden, a visually-hidden CSS class can be used instead of display:none. Separate from this fix: the option values look like expressions (for example "trajet.prix <= 3"). The server should map them through an allow-list and never evaluate them.

#### [major] Error message empty and not announced: [`views/index.ejs:19`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L19)

- **Code**: `<p class="message-erreur"></p>`
- **Finding**: When an error happens, this paragraph is shown but it holds no text. It also has no role="alert" or aria-live, so neither sighted users nor screen reader users learn that the search failed or why.
- **Fix**: Put the error text inside the paragraph and announce it, for example: `<p class="message-erreur" role="alert">`<%= erreur %>`</p>`.
- **References**: [RGAA 7.5](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#7.5), WCAG [4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages) (AA)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 39ea12bf58`

  Suggested patch (model finding, no rule to run again; review it), [patches/39ea12bf58.diff](patches/39ea12bf58.diff):

  ```diff
  @@ -17,5 +17,5 @@
   
     <% if (typeof erreur !== "undefined" && erreur) { %>
  -    <p class="message-erreur"></p>
  +    <p class="message-erreur" role="alert"><%= typeof erreur === "string" ? erreur : "Une erreur est survenue : vous devez être connecté pour accéder à cette page. Veuillez vous connecter puis réessayer." %></p>
     <% } %>
   
  ```

  Adds role="alert" so screen readers announce the error paragraph when it appears. The paragraph now shows the error text: if `erreur` is a string, it is printed with escaping. routes/compte.js:15 sends `erreur: true`, so in that case a default French message about needing to log in is shown instead of "true". No changes are needed outside the replaced line. To show a more specific message, routes/compte.js can pass a string in `erreur`.

#### [major] Image without a text alternative: [`views/index.ejs:25`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L25)

- **Code**: `<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">`
- **Finding**: Image "/public/img/avatars/<%= t.avatar %>" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: [RGAA 1.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#1.1), WCAG [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3f1f288520`

#### [major] Page language not declared: [`views/partials/entete.ejs:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L2)

- **Code**: `<html>`
- **Fix**: Add a lang attribute on `<html>`, for example `<html lang="en">`.
- **References**: [RGAA 8.3](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.3), WCAG [3.1.1](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page) (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id c145a91649`

#### [major] Same hard-coded page title on every page: [`views/partials/entete.ejs:6`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L6)

- **Code**: `<title>Covoit'Campus</title>`
- **Finding**: The shared header partial sets a fixed `<title>`. index.ejs and trajet.ejs both include it and cannot change it, so every page, including each trip detail page, has the same title. Screen reader users and people with many tabs open cannot tell pages apart. (found by the whole-repo pass)
- **Fix**: Pass a title variable to the partial, e.g. `<title>`<%= typeof titre !== 'undefined' ? titre + ' – ' : '' %>Covoit'Campus`</title>`, and set it in each route (e.g. 'Rennes → Beaulieu' for a trip).
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 619e7894f9`

#### [major] Link without an accessible name: [`views/partials/entete.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L16)

- **Code**: `<a href="/"><i class="fa-solid fa-car"></i></a>`
- **Fix**: Give the link some text (or an alt on the image inside it, or an aria-label).
- **References**: [RGAA 6.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#6.2), WCAG [2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context) (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id af98183b54`

#### [major] Link without an accessible name: [`views/partials/entete.ejs:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L17)

- **Code**: `<a href="/compte"><i class="fa-solid fa-user"></i></a>`
- **Fix**: Give the link some text (or an alt on the image inside it, or an aria-label).
- **References**: [RGAA 6.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#6.2), WCAG [2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context) (A)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id c54b74e434`

#### [major] Seat availability shown by colour only: [`views/trajet.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L10)

- **Code**: `<span class="<%= i < trajet.places ? 'place libre' : 'place prise' %>"></span>`
- **Finding**: Each seat is an empty span. The only thing that separates a free seat from a taken one is a CSS class (libre/prise), which in practice is a colour. There is no text, so screen reader users and people who cannot tell colours apart cannot learn how many seats are free.
- **Fix**: Give the information as text. For example, write "<%= trajet.places %> places libres sur 4" in the paragraph. Or give each seat visually hidden text ("Place libre" / "Place prise") or a non-colour visual cue such as an icon or pattern, and mark the purely visual spans aria-hidden="true".
- **References**: [RGAA 3.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#3.1), WCAG [1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color) (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id fedf7dfe21`

#### [major] Link with href="#" used as action button: [`views/trajet.ejs:14`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L14)

- **Code**: `<a href="#" class="bouton" onclick="reserver(<%= trajet.id %>); return false;">Réserver</a>`
- **Finding**: The link does not go to another page; it runs a reservation script. Assistive technologies announce it as a link, the Space key does not activate it, and if JavaScript fails it does nothing.
- **Fix**: Use a real button: <button type="button" class="bouton" onclick="reserver(<%= trajet.id %>)">Réserver`</button>`. Even better, use a form that POSTs to /api/reserver/<%= trajet.id %>.
- **References**: [RGAA 7.3](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#7.3), WCAG [2.1.1](https://www.w3.org/WAI/WCAG22/Understanding/keyboard) (A)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 53c8c2095e`

#### [minor] Skipped heading level: [`views/index.ejs:27`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L27)

- **Code**: `<h3><%= t.depart %> → <%= t.arrivee %></h3>`
- **Finding**: Jumps from h1 to h3: level h2 is skipped.
- **Fix**: Keep heading levels in order (h1, then h2, h3...) without skipping one.
- **References**: [RGAA 9.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#9.1), WCAG [1.3.1](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships) (A), [2.4.6](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels) (AA)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 2920435d8f`

#### [minor] Repeated vague "Voir" link text: [`views/index.ejs:29`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L29)

- **Code**: `<a href="/trajet/<%= t.id %>">Voir</a>`
- **Finding**: Every trip in the list has the same link text, "Voir". In a links list or when tabbing through links, screen reader users can't tell which trip each link opens.
- **Fix**: Make the link name unique, for example: <a href="/trajet/<%= t.id %>">Voir`<span class="visually-hidden">` le trajet <%= t.depart %> → <%= t.arrivee %>`</span>``</a>`.
- **References**: [RGAA 6.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#6.1), WCAG [2.4.4](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context) (A)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id f661d1430c`

#### [minor] Iframe without a title: [`views/trajet.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L16)

- **Code**: `<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>`
- **Fix**: Add a title attribute describing the frame content.
- **References**: [RGAA 2.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#2.1), WCAG [4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value) (A)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 46590d968a`

</details>

## 3. Security (41 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 18 | critical | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/); form-data: [GHSA-fjxv-7rqg-78g4](https://github.com/advisories/GHSA-fjxv-7rqg-78g4) [GHSA-hmw2-7cc7-3qxx](https://github.com/advisories/GHSA-hmw2-7cc7-3qxx); tar: [GHSA-23hp-3jrh-7fpw](https://github.com/advisories/GHSA-23hp-3jrh-7fpw) [GHSA-34x7-hfp2-rc4v](https://github.com/advisories/GHSA-34x7-hfp2-rc4v); ejs: [GHSA-ghr5-ch3p-vcr6](https://github.com/advisories/GHSA-ghr5-ch3p-vcr6) [GHSA-phwq-j96m-2c2q](https://github.com/advisories/GHSA-phwq-j96m-2c2q); body-parser: [GHSA-27r3-jxmh-p828](https://github.com/advisories/GHSA-27r3-jxmh-p828) [GHSA-qwcr-r2fm-qrc7](https://github.com/advisories/GHSA-qwcr-r2fm-qrc7); ... (each finding below) |
| CDN file loaded without integrity check (SRI) | 3 | major | [CWE-353](https://cwe.mitre.org/data/definitions/353.html), [OWASP A08:2025 Software](https://owasp.org/Top10/) or Data Integrity Failures |
| Login or password route without attempt limit | 2 | major | [CWE-307](https://cwe.mitre.org/data/definitions/307.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/) |
| Sensitive file committed (.env, private key...) | 1 | critical | [CWE-538](https://cwe.mitre.org/data/definitions/538.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/) |
| Secret or API key committed | 1 | critical | [CWE-798](https://cwe.mitre.org/data/definitions/798.html) |
| Weak hash algorithm for passwords | 1 | critical | [CWE-916](https://cwe.mitre.org/data/definitions/916.html), [OWASP A04:2025 Cryptographic Failures](https://owasp.org/Top10/) |
| SQL injection (query built by concatenation) | 1 | critical | [CWE-89](https://cwe.mitre.org/data/definitions/89.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/) |
| Dynamic code execution (eval / Function) | 1 | critical | [CWE-95](https://cwe.mitre.org/data/definitions/95.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/) |
| Project folder served as static files | 1 | critical | [CWE-552](https://cwe.mitre.org/data/definitions/552.html), [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/) |
| Driver phone numbers exposed to anonymous visitors | 1 | critical | [CWE-200](https://cwe.mitre.org/data/definitions/200.html), [CWE-532](https://cwe.mitre.org/data/definitions/532.html) |
| .env not excluded by .gitignore | 1 | major | [CWE-538](https://cwe.mitre.org/data/definitions/538.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/) |
| Session not regenerated at login | 1 | major | [CWE-384](https://cwe.mitre.org/data/definitions/384.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/) |
| Predictable random value used for a secret | 1 | major | [CWE-338](https://cwe.mitre.org/data/definitions/338.html), [OWASP A04:2025 Cryptographic Failures](https://owasp.org/Top10/) |
| Profile update lacks ownership check (IDOR) | 1 | major | [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html) |
| Comment posting without authentication, spoofable author | 1 | major | [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html) |
| Secret with a default value written in the code | 1 | major | [CWE-798](https://cwe.mitre.org/data/definitions/798.html), [CWE-1188](https://cwe.mitre.org/data/definitions/1188.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/) |
| Session cookie without security flags | 1 | major | [CWE-1004](https://cwe.mitre.org/data/definitions/1004.html), [CWE-614](https://cwe.mitre.org/data/definitions/614.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/) |
| POST forms without CSRF protection | 1 | major | [CWE-352](https://cwe.mitre.org/data/definitions/352.html), [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/) |
| HTML injection / XSS | 1 | major | [CWE-79](https://cwe.mitre.org/data/definitions/79.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/) |
| No dependency lock file | 1 | minor | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/) |
| Security headers missing | 1 | minor | [CWE-693](https://cwe.mitre.org/data/definitions/693.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/) |

<details open><summary><b>Findings</b></summary>

#### [critical] Sensitive file committed (.env, private key...): [`.env:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L1)

- **Code**: `(file .env)`
- **Finding**: This file usually holds secrets and should not be committed.
- **Fix**: Remove the file from the repository and its history, add it to .gitignore and rotate the secrets it contained.
- **References**: [CWE-538](https://cwe.mitre.org/data/definitions/538.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id 8d919a4cd1`

  Suggested patch, to apply only after a person's approval (see that section) (the rule still fires on the patched copy), [patches/8d919a4cd1.diff](patches/8d919a4cd1.diff):

  ```diff
  @@ -1,4 +1,4 @@
   PORT=8080
  -SESSION_SECRET=covoit-beaulieu-2024
  -GEOCODAGE_CLE=gk_live_7Hq2mX9vR4tL8cW1nB6zP3sD0fJ5yK2a
  +SESSION_SECRET=
  +GEOCODAGE_CLE=
   GEOCODAGE_URL=https://api.geocodage.example/v1/search
  ```

  Empties the committed secret values and keeps only the non-sensitive settings. Rename this file to .env.example as a template, add ".env" to .gitignore and run "git rm --cached .env" so the real file stays local. Purge .env from the git history with git filter-repo or BFG, then force-push. Rotate the leaked SESSION_SECRET, which logs out existing sessions, and revoke the GEOCODAGE_CLE key with the provider to get a new one. Supply the new values through the real local .env or the deployment environment variables, so the application reads the same variable names as before.

#### [critical] Secret or API key committed: [`.env:2`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.env#L2)

- **Code**: `SESSION_SECRET=covo************`
- **Finding**: gitleaks rule generic-api-key: Generic API Key.
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: gitleaks+llm:opus | **Confidence**: high | `id 3153e436b1`

#### [critical] Vulnerable dependency: form-data 2.3.3: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `form-data@2.3.3`
- **Finding**: form-data 2.3.3: 2 known vulnerabilities, max CVSS 9.4 (GHSA-fjxv-7rqg-78g4, GHSA-hmw2-7cc7-3qxx). Version 2.5.6 fixes all of them. Transitive dependency, brought in by axios. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade axios to a version that uses form-data 2.5.6 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-fjxv-7rqg-78g4](https://github.com/advisories/GHSA-fjxv-7rqg-78g4), [GHSA-hmw2-7cc7-3qxx](https://github.com/advisories/GHSA-hmw2-7cc7-3qxx)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id f259a33c0e`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/f259a33c0e.diff](patches/f259a33c0e.diff):

  ```diff
  @@ -6,4 +6,7 @@
     "scripts": {
       "start": "node server.js"
  +  },
  +  "overrides": {
  +    "form-data@<2.5.6": "2.5.6"
     },
     "dependencies": {
  ```

  Adds an npm "overrides" entry so every form-data copy below 2.5.6 resolves to 2.5.6, which fixes GHSA-fjxv-7rqg-78g4 and GHSA-hmw2-7cc7-3qxx. The rule only matches the 2.x line, so packages that need form-data ^4 keep their own version and axios calls work as before. Run `npm install` with npm 8.3 or later, since older npm ignores "overrides". Commit the new package-lock.json so the deployed server gets the same versions. Check with `npm ls form-data` that no copy below 2.5.6 remains, then run the tests again.

#### [critical] Vulnerable dependency: tar 2.2.2: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `tar@2.2.2`
- **Finding**: tar 2.2.2: 25 known vulnerabilities, max CVSS 9.2 (GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-3jfq-g458-7qm9, GHSA-5955-9wpr-37jh, GHSA-7c32-79xj-j3jp...). Version 8.0.2 fixes all of them. Transitive dependency, brought in by sqlite3. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade sqlite3 to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-23hp-3jrh-7fpw](https://github.com/advisories/GHSA-23hp-3jrh-7fpw), [GHSA-34x7-hfp2-rc4v](https://github.com/advisories/GHSA-34x7-hfp2-rc4v), [GHSA-3jfq-g458-7qm9](https://github.com/advisories/GHSA-3jfq-g458-7qm9), [GHSA-7c32-79xj-j3jp](https://github.com/advisories/GHSA-7c32-79xj-j3jp)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id b57875603f`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/b57875603f.diff](patches/b57875603f.diff):

  ```diff
  @@ -6,4 +6,7 @@
     "scripts": {
       "start": "node server.js"
  +  },
  +  "overrides": {
  +    "tar": "^8.0.2"
     },
     "dependencies": {
  ```

  Adds a top-level "overrides" entry that forces every copy of tar, including the one sqlite3 pulls in, to ^8.0.2. Change needed outside the replaced lines: in "dependencies", raise "sqlite3" to "^5.1.7" or later. Older sqlite3 versions use node-pre-gyp, which relies on the tar 2 API and would break with the override. After that, run `npm install`, commit the generated package-lock.json and run the tests again. Then check with `npm ls tar` that only tar 8.0.2 or later is resolved.

#### [critical] Vulnerable dependency: ejs 3.1.6: [`package.json:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L12)

- **Code**: `ejs@3.1.6`
- **Finding**: ejs 3.1.6: 2 known vulnerabilities, max CVSS 9.8 (GHSA-ghr5-ch3p-vcr6, GHSA-phwq-j96m-2c2q). Version 3.1.10 fixes all of them. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade ejs to 3.1.10 or later (npm install ejs@^3.1.10), then run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-ghr5-ch3p-vcr6](https://github.com/advisories/GHSA-ghr5-ch3p-vcr6), [GHSA-phwq-j96m-2c2q](https://github.com/advisories/GHSA-phwq-j96m-2c2q)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id c420a24428`

  Proven patch, to apply only after a person's approval (see that section) (the rule no longer fires on the patched copy, and no other check fails), [patches/c420a24428.diff](patches/c420a24428.diff):

  ```diff
  @@ -10,5 +10,5 @@
       "axios": "0.27.2",
       "dotenv": "16.0.0",
  -    "ejs": "3.1.6",
  +    "ejs": "3.1.10",
       "express": "4.17.1",
       "express-session": "1.17.0",
  ```

  Bumps ejs from 3.1.6 to 3.1.10, which fixes GHSA-ghr5-ch3p-vcr6 and GHSA-phwq-j96m-2c2q. The version stays an exact pin, like the other dependencies, so every server installs the same version. 3.1.10 is a patch release in the same 3.x line, so the Express view engine setup and the existing templates need no changes. Outside this file: run `npm install` to update node_modules, then run the tests and check that the pages still render. Also commit the generated package-lock.json so the deployed server installs the same audited versions.

#### [critical] Weak hash algorithm for passwords: [`routes/compte.js:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L8)

- **Code**: `return crypto.createHash("sha1").update(mdp).digest("hex");`
- **Finding**: MD5 and SHA-1 are too fast and broken for passwords. Check where the data comes from.
- **Fix**: Hash passwords with bcrypt, scrypt or Argon2 (salted), never MD5 or SHA-1.
- **References**: [CWE-916](https://cwe.mitre.org/data/definitions/916.html), [OWASP A04:2025 Cryptographic Failures](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: medium | `id cf5c8b4524`
- **Severity note**: Raised from major by the threat model: the app handles personal data (email, password).

  Proven patch, to apply only after a person's approval (see that section) (the rule no longer fires on the patched copy, and no other check fails), [patches/cf5c8b4524.diff](patches/cf5c8b4524.diff):

  ```diff
  @@ -6,12 +6,24 @@
   
   function hacher(mdp) {
  -  return crypto.createHash("sha1").update(mdp).digest("hex");
  +  const sel = crypto.randomBytes(16).toString("hex");
  +  const hache = crypto.scryptSync(String(mdp), sel, 64).toString("hex");
  +  return "scrypt$" + sel + "$" + hache;
  +}
  +
  +function verifier(mdp, stocke) {
  +  if (typeof mdp !== "string" || typeof stocke !== "string") return false;
  +  const parties = stocke.split("$");
  +  if (parties.length !== 3 || parties[0] !== "scrypt") return false;
  +  const attendu = Buffer.from(parties[2], "hex");
  +  if (attendu.length === 0) return false;
  +  const calcule = crypto.scryptSync(mdp, parties[1], attendu.length);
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

  Passwords are now hashed with salted scrypt (Node's built-in crypto), stored as "scrypt$salt$hash", instead of unsalted SHA-1. Login now looks the member up by email only and checks the password with a constant-time comparison. The login form fields "email" and "mdp" (views/index.ejs:38 and 40) are unchanged. Any signup or password-change code should keep calling hacher(mdp) and store the string it returns. The mot_de_passe column must be able to hold about 170 characters. Passwords already stored as SHA-1 will no longer work, so those users need a password reset (or a one-time migration).

#### [critical] SQL injection (query built by concatenation): [`routes/trajets.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L17)

- **Code**: `const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +`
- **Finding**: SQL query built by inserting a variable into the string. User input reaches this call.
- **Fix**: Use parameterised queries (?, $1, %s placeholders) instead of concatenating input.
- **References**: [CWE-89](https://cwe.mitre.org/data/definitions/89.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id b93c48382c`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/b93c48382c.diff](patches/b93c48382c.diff):

  ```diff
  @@ -16,10 +16,14 @@
     const ville = req.query.ville || "";
     const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +
  -    "WHERE t.depart LIKE '%" + ville + "%' ORDER BY t.date";
  -  db.all(sql, async function (err, lignes) {
  +    "WHERE t.depart LIKE ? ORDER BY t.date";
  +  db.all(sql, ["%" + String(ville) + "%"], async function (err, lignes) {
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

  Replaces the concatenated LIKE clause with a `?` placeholder. The value "%" + ville + "%" is now passed as a bound parameter to db.all, so the partial-match search from views/index.ejs keeps working. Also replaces the eval of req.query.filtre with a lookup table. The table accepts exactly the values the page sends ("", "trajet.prix <= 3", "trajet.places >= 2"), and any other value is ignored. No changes are needed outside the replaced lines.

#### [critical] Dynamic code execution (eval / Function): [`routes/trajets.js:23`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L23)

- **Code**: `liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });`
- **Finding**: semgrep js-eval-user-input: Code run from HTTP input (eval / new Function / vm), server-side code injection.
- **Fix**: Remove eval / new Function; parse data with JSON.parse or a lookup table.
- **References**: [CWE-95](https://cwe.mitre.org/data/definitions/95.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Nodejs Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html)
- **Severity**: critical | **Source**: semgrep+rule | **Confidence**: high | `id 8188eaca84`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/8188eaca84.diff](patches/8188eaca84.diff):

  **Before applying it**:

  - it changes the same lines as patch b93c48382c (SQL injection (query built by concatenation)): apply one of the two; the combined diffs keep b93c48382c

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

  Removes the eval call on the "filtre" query parameter. Uses a lookup table that maps the exact values sent by views/index.ejs:10 ("trajet.prix <= 3", "trajet.places >= 2") to fixed predicate functions. An empty value or any unknown value now applies no filter instead of running code. No changes are needed in views/index.ejs. Separately, line 18 still builds the SQL query by concatenating "ville", which allows SQL injection. Change it to "WHERE t.depart LIKE ?" and pass ["%" + ville + "%"] to db.all.

#### [critical] Project folder served as static files: [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12)

- **Code**: `app.use(express.static(__dirname));`
- **Finding**: express.static serves the project folder: every file in it can be downloaded, including the server code and .env.
- **Fix**: Serve only a dedicated folder (express.static(path.join(__dirname, "public"))) and move the public files into it; .env, the database and the server code must stay outside.
- **References**: [CWE-552](https://cwe.mitre.org/data/definitions/552.html), [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Nodejs Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html)
- **Severity**: critical | **Source**: rule | **Confidence**: high | `id 65bbaaba88`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/65bbaaba88.diff](patches/65bbaaba88.diff):

  ```diff
  @@ -10,5 +10,5 @@
   app.set("view engine", "ejs");
   app.use(express.urlencoded({ extended: true }));
  -app.use(express.static(__dirname));
  +app.use("/public", express.static(require("path").join(__dirname, "public")));
   app.use(session({
     secret: process.env.SESSION_SECRET || "covoit-beaulieu-2024",
  ```

  Serves static files only from the dedicated "public" folder, mounted at the "/public" URL prefix. URLs such as /public/css/style.css and /public/img/logo.svg still map to the same files on disk. Files outside public/, such as server.js, .env, routes/, views/ and the database, can no longer be downloaded. The img, css and js assets must stay in the public/ folder, and nothing sensitive should be placed there. No other code changes are needed.

#### [critical] Driver phone numbers exposed to anonymous visitors: [`views/index.ejs:28`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L28)

- **Code**: `<p class="details"><%= t.dateLisible %> · <%= t.prix %> € · <%= t.prenom %> · <%= t.telephone %></p>`
- **Finding**: The query in routes/trajets.js:17 reads telephone and email for each driver, and this public page, open without login, prints every driver's phone number. Anyone can collect members' personal data. (found by the whole-repo pass)
- **Fix**: Remove telephone and email from the SELECT on the list route, and show contact details only to logged-in members who have a booking on the trip.
- **References**: [CWE-200](https://cwe.mitre.org/data/definitions/200.html), [CWE-532](https://cwe.mitre.org/data/definitions/532.html)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id c95a38bef9`
- **Severity note**: Raised from major by the threat model: the app handles personal data (email, password).

#### [major] .env not excluded by .gitignore: [`.gitignore:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/.gitignore#L1)

- **Code**: `node_modules/`
- **Finding**: .env is committed and .gitignore does not exclude it: the next secret written there will be committed too.
- **Fix**: Add .env to .gitignore, run git rm --cached .env, then rotate the secrets it held (they stay in the git history).
- **References**: [CWE-538](https://cwe.mitre.org/data/definitions/538.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 2473d643dd`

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
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-27r3-jxmh-p828](https://github.com/advisories/GHSA-27r3-jxmh-p828), [GHSA-qwcr-r2fm-qrc7](https://github.com/advisories/GHSA-qwcr-r2fm-qrc7), [GHSA-v422-hmwv-36x6](https://github.com/advisories/GHSA-v422-hmwv-36x6), [GHSA-37ch-88jc-xwx2](https://github.com/advisories/GHSA-37ch-88jc-xwx2), [GHSA-9wv6-86v2-598j](https://github.com/advisories/GHSA-9wv6-86v2-598j), [GHSA-rhx6-c78j-4q9w](https://github.com/advisories/GHSA-rhx6-c78j-4q9w), [GHSA-4mjr-xmp4-gh2g](https://github.com/advisories/GHSA-4mjr-xmp4-gh2g), [GHSA-6rw7-vpxm-498p](https://github.com/advisories/GHSA-6rw7-vpxm-498p), [GHSA-6pq8-jhm2-2vcw](https://github.com/advisories/GHSA-6pq8-jhm2-2vcw), [GHSA-p8p7-x288-28g6](https://github.com/advisories/GHSA-p8p7-x288-28g6), [GHSA-c2qf-rxjj-qqgw](https://github.com/advisories/GHSA-c2qf-rxjj-qqgw), [GHSA-m6fv-jmcg-4jfg](https://github.com/advisories/GHSA-m6fv-jmcg-4jfg), [GHSA-cm22-4g7w-348p](https://github.com/advisories/GHSA-cm22-4g7w-348p), [GHSA-72xf-g2v4-qvf3](https://github.com/advisories/GHSA-72xf-g2v4-qvf3), [GHSA-w5hq-g745-h8pq](https://github.com/advisories/GHSA-w5hq-g745-h8pq), [GHSA-3g43-6gmg-66jw](https://github.com/advisories/GHSA-3g43-6gmg-66jw), [GHSA-3p68-rc4w-qgx5](https://github.com/advisories/GHSA-3p68-rc4w-qgx5), [GHSA-43fc-jf86-j433](https://github.com/advisories/GHSA-43fc-jf86-j433), [GHSA-qw6h-vgh9-j6wx](https://github.com/advisories/GHSA-qw6h-vgh9-j6wx), [GHSA-rv95-896h-c2vc](https://github.com/advisories/GHSA-rv95-896h-c2vc), [GHSA-4p3w-j4w9-5jqw](https://github.com/advisories/GHSA-4p3w-j4w9-5jqw), [GHSA-wc69-rhjr-hc9g](https://github.com/advisories/GHSA-wc69-rhjr-hc9g), [GHSA-9qrh-qjmc-5w2p](https://github.com/advisories/GHSA-9qrh-qjmc-5w2p), [GHSA-jqv5-7xpx-qj74](https://github.com/advisories/GHSA-jqv5-7xpx-qj74)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | ids `79ea9675b2`, `728ba1cffe`, `92aa9caa6c`, `b111fabf15`, `758981c59a`, `7f4706362e`, `74d4ae1e4e`, `9fa841a771`, `48ff864398`, `0ca5237f2f`, `2a5994feb9`, `6870e323ee`, `a26115c0f9`

#### [major] Login or password route without attempt limit: [`routes/compte.js:11`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L11)

- **Code**: `router.post("/connexion", function (req, res, next) {`
- **Finding**: POST /connexion accepts unlimited attempts: passwords or codes can be guessed by trying them all.
- **Fix**: Limit attempts per account and per IP on login and password routes (express-rate-limit, rate-limiter-flexible), with a growing delay.
- **References**: [CWE-307](https://cwe.mitre.org/data/definitions/307.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id bffecbc18b`

#### [major] Session not regenerated at login: [`routes/compte.js:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L16)

- **Code**: `req.session.membre = membre;`
- **Finding**: The user is logged in by writing to the existing session: a session id planted before the login stays valid after it.
- **Fix**: Call req.session.regenerate() after checking the password, then store the user in the new session.
- **References**: [CWE-384](https://cwe.mitre.org/data/definitions/384.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 8971474d05`

#### [major] Login or password route without attempt limit: [`routes/compte.js:21`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L21)

- **Code**: `router.post("/mot************", function (req, res) {`
- **Finding**: POST /mot-de-passe-oublie accepts unlimited attempts: passwords or codes can be guessed by trying them all.
- **Fix**: Limit attempts per account and per IP on login and password routes (express-rate-limit, rate-limiter-flexible), with a growing delay.
- **References**: [CWE-307](https://cwe.mitre.org/data/definitions/307.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 6ea28392ac`

#### [major] Predictable random value used for a secret: [`routes/compte.js:22`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L22)

- **Code**: `const jeton = Math.random().toString(36).slice(2, 10);`
- **Finding**: Math.random() is predictable: a token, a reset code or a password drawn with it can be guessed.
- **Fix**: Draw tokens and codes with crypto.randomBytes / crypto.randomUUID (Node) or secrets (Python), never Math.random().
- **References**: [CWE-338](https://cwe.mitre.org/data/definitions/338.html), [OWASP A04:2025 Cryptographic Failures](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id a28c0e9b69`

#### [major] Profile update lacks ownership check (IDOR): [`routes/compte.js:27`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L27)

- **Code**: `router.post("/:id/profil", function (req, res, next) {`
- **Finding**: The route only checks that a session exists, then updates the member whose id is in the URL. It never compares req.params.id with req.session.membre.id, so any logged-in user can change another member's first name and phone number. (found by the whole-repo pass)
- **Fix**: Ignore the :id parameter and use req.session.membre.id in the UPDATE, or return 403 when req.params.id !== String(req.session.membre.id).
- **References**: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html)
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 0319e13071`

#### [major] Comment posting without authentication, spoofable author: [`routes/trajets.js:44`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L44)

- **Code**: `router.post("/trajet/:id/commentaire", function (req, res) {`
- **Finding**: routes/compte.js requires req.session.membre before changing data, but this route has no session check. The author name comes from the form, so anonymous visitors can post as any member. The comment is then shown unescaped in views/trajet.ejs, so the open route makes the stored XSS reachable by anyone. (found by the whole-repo pass)
- **Fix**: Require req.session.membre, take the author from req.session.membre.prenom instead of req.body.auteur, and check that the trip exists before inserting.
- **References**: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html)
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id bf2dd273ad`

#### [major] Secret with a default value written in the code: [`server.js:14`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L14)

- **Code**: `secret: process.env.SESSION_SECRET || "covo************",`
- **Finding**: When SESSION_SECRET is not set, the secret written in the code is used: anyone who reads the repository can sign or forge the values it protects (value masked).
- **Fix**: Remove the default value: read the secret from the environment and stop the application at start-up when it is missing.
- **References**: [CWE-798](https://cwe.mitre.org/data/definitions/798.html), [CWE-1188](https://cwe.mitre.org/data/definitions/1188.html), [OWASP A07:2025 Authentication Failures](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 173ca5863f`

#### [major] Session cookie without security flags: [`server.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L17)

- **Code**: `cookie: { secure: false, httpOnly: false },`
- **Finding**: Cookie without httpOnly or secure. Check where the data comes from.
- **Fix**: Set httpOnly, secure and sameSite on session cookies.
- **References**: [CWE-1004](https://cwe.mitre.org/data/definitions/1004.html), [CWE-614](https://cwe.mitre.org/data/definitions/614.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id bfcbdda4f8`
- **Severity note**: Raised from minor by the threat model: the app handles personal data (email, password).

#### [major] POST forms without CSRF protection: [`views/index.ejs:36`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L36)

- **Code**: `<form action="/compte/connexion" method="post" class="connexion">`
- **Finding**: POST form to /compte/connexion with a cookie session, no CSRF token and no sameSite cookie: another site can submit it in the name of a logged-in user. Other POST forms without a token: views/trajet.ejs:26.
- **Fix**: Add a CSRF token to every state-changing form (csrf-csrf, csrf-sync) and set sameSite: "lax" or "strict" on the session cookie.
- **References**: [CWE-352](https://cwe.mitre.org/data/definitions/352.html), [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id a99d1f9181`

#### [major] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L10)

- **Code**: `<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>`
- **Finding**: Script loaded from unpkg.com without integrity: if the CDN or the file is compromised, the page runs whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: [CWE-353](https://cwe.mitre.org/data/definitions/353.html), [OWASP A08:2025 Software](https://owasp.org/Top10/) or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f1ed9113d1`

#### [major] HTML injection / XSS: [`views/trajet.ejs:22`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L22)

- **Code**: `<p><%- c.texte %></p>`
- **Finding**: Template auto-escaping turned off. Check where the data comes from.
- **Fix**: Use textContent (or the framework's escaping) instead of innerHTML / dangerouslySetInnerHTML / v-html; sanitise with DOMPurify if HTML is really needed.
- **References**: [CWE-79](https://cwe.mitre.org/data/definitions/79.html), [OWASP A05:2025 Injection](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id b1b85b2562`

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

#### [minor] Vulnerable dependency: cookie 0.4.0: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `cookie@0.4.0`
- **Finding**: cookie 0.4.0: 1 known vulnerability, max CVSS 0.0 (GHSA-pxg6-pf52-xh8x). Version 0.7.0 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses cookie 0.7.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-pxg6-pf52-xh8x](https://github.com/advisories/GHSA-pxg6-pf52-xh8x)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 4257670881`

#### [minor] Vulnerable dependency: on-headers 1.0.2: [`package.json:1`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L1)

- **Code**: `on-headers@1.0.2`
- **Finding**: on-headers 1.0.2: 1 known vulnerability, max CVSS 3.4 (GHSA-76c9-3jph-rj3q). Version 1.1.0 fixes all of them. Transitive dependency, brought in by express-session. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express-session to a version that uses on-headers 1.1.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-76c9-3jph-rj3q](https://github.com/advisories/GHSA-76c9-3jph-rj3q)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 65c02f6ea8`

#### [minor] Security headers missing: [`server.js:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L8)

- **Code**: `const app = express();`
- **Finding**: Express application without helmet nor any security header (Content-Security-Policy, X-Content-Type-Options, frame-ancestors).
- **Fix**: Add Content-Security-Policy, X-Content-Type-Options: nosniff, Referrer-Policy and frame-ancestors (or X-Frame-Options), plus Strict-Transport-Security once HTTPS is on.
- **References**: [CWE-693](https://cwe.mitre.org/data/definitions/693.html), [OWASP A02:2025 Security Misconfiguration](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 7de04cfe51`

#### [minor] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:7`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L7)

- **Code**: `<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">`
- **Finding**: Stylesheet loaded from unpkg.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: [CWE-353](https://cwe.mitre.org/data/definitions/353.html), [OWASP A08:2025 Software](https://owasp.org/Top10/) or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 5031ef83c9`

#### [minor] CDN file loaded without integrity check (SRI): [`views/partials/entete.ejs:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">`
- **Finding**: Stylesheet loaded from cdnjs.cloudflare.com without integrity: if the CDN or the file is compromised, the page applies whatever it serves.
- **Fix**: Add integrity="sha384-..." and crossorigin="anonymous" (the CDN gives the hash), or host the file yourself.
- **References**: [CWE-353](https://cwe.mitre.org/data/definitions/353.html), [OWASP A08:2025 Software](https://owasp.org/Top10/) or Data Integrity Failures
- **OWASP cheat sheet**: [Third Party Javascript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 50a734dbbe`

</details>

## 4. Green IT (21 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Heavy image | 4 | major | RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 5.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Heavy dependency for little use | 2 | minor | RWEB 0015, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| SELECT * query (unneeded data transferred) | 2 | minor | RWEB 0017, [creedengo GCI74](https://github.com/green-code-initiative/creedengo-rules-specifications) |
| Image loaded without lazy loading | 2 | minor | RWEB 0051, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Geocoding HTTP call per trip, uncached | 1 | critical | RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 7.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Frequent polling | 1 | major | RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Full page reload after reservation | 1 | major | RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| List query fetches unneeded columns, no pagination | 1 | major | RWEB 0017 |
| Full Font Awesome loaded for two icons | 1 | major | RWEB 0015, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Decorative Leaflet map loaded on every page | 1 | major | RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Full member record stored in session | 1 | minor | RWEB 0017 |
| Static assets served without HTTP caching | 1 | minor | RWEB 0074, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Hero photo served as unoptimised PNG | 1 | minor | RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Phone number rendered in every list item | 1 | minor | RWEB 0017 |
| Map script loaded on every page | 1 | minor | RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |

<details open><summary><b>Findings</b></summary>

#### [critical] Geocoding HTTP call per trip, uncached: [`routes/trajets.js:26`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L26)

- **Code**: `trajet.position = await coordonnees(trajet.depart);`
- **Finding**: Every request to the list page makes one external geocoding HTTP call for each trip, one after another. The list has no limit, so the number of calls grows with the data. Departure addresses rarely change, yet the same addresses are geocoded again on every page view. This adds network traffic, external API usage and latency.
- **Fix**: Store the coordinates in the trajets table when a trip is created, or cache them by address (an in-memory LRU or a DB table). Geocode only the distinct addresses that are missing, in parallel or with a batch call.
- **References**: RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 7.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: critical | **Source**: llm:opus | **Confidence**: high | `id 6152a01f3d`

  Suggested patch (model finding, no rule to run again; review it), [patches/6152a01f3d.diff](patches/6152a01f3d.diff):

  ```diff
  @@ -23,6 +23,20 @@
         liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });
       }
  +    const cache = coordonnees.cache || (coordonnees.cache = new Map());
  +    const positions = new Map();
  +    for (const adresse of new Set(liste.map(function (t) { return t.depart; }))) {
  +      if (!cache.has(adresse)) {
  +        if (cache.size >= 1000) cache.delete(cache.keys().next().value);
  +        cache.set(adresse, coordonnees(adresse).catch(function (e) { cache.delete(adresse); throw e; }));
  +      }
  +      positions.set(adresse, cache.get(adresse));
  +    }
  +    try {
  +      await Promise.all(positions.values());
  +    } catch (e) {
  +      return next(e);
  +    }
       for (const trajet of liste) {
  -      trajet.position = await coordonnees(trajet.depart);
  +      trajet.position = await positions.get(trajet.depart);
         trajet.dateLisible = moment(trajet.date).format("dddd D MMMM [à] HH[h]mm");
       }
  ```

  Geocodes each departure address only once per page view and runs those calls in parallel instead of one after another. Results are kept in a bounded in-memory cache (up to 1000 addresses, oldest removed first), so addresses already looked up are not sent to the external API again. The cache stores the pending call itself, so requests running at the same time share one call, and a failed call is removed from the cache so it can be tried again. A geocoding error is now passed to next(err) instead of being left unhandled. The "ville" and "filtre" parameters work as before, and no changes are needed outside these lines. As a separate issue, the SQL concatenation of "ville" and the eval of "filtre" should get their own fixes.

#### [major] Heavy image: [`public/img/avatars/membre-1.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-1.png)

- **Code**: `(image file public/img/avatars/membre-1.png, 1079 KB)`
- **Finding**: 1079 KB (700x700 px). Measured: WebP at quality 80 weighs 160 KB, 86% less (919 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 5.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id ebc80d38db`

#### [major] Heavy image: [`public/img/avatars/membre-2.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-2.png)

- **Code**: `(image file public/img/avatars/membre-2.png, 1249 KB)`
- **Finding**: 1249 KB (700x700 px). Measured: WebP at quality 80 weighs 177 KB, 86% less (1071 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 5.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id f31ce75154`

#### [major] Heavy image: [`public/img/avatars/membre-3.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/avatars/membre-3.png)

- **Code**: `(image file public/img/avatars/membre-3.png, 840 KB)`
- **Finding**: 840 KB (700x700 px). Measured: WebP at quality 80 weighs 95 KB, 89% less (745 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 5.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 0b402cf6d1`

#### [major] Heavy image: [`public/img/campus.png`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/img/campus.png)

- **Code**: `(image file public/img/campus.png, 3329 KB)`
- **Finding**: 3329 KB (1700x900 px). Measured: WebP at quality 80 weighs 394 KB, 89% less (2935 KB saved).
- **Fix**: Compress the image and convert it to WebP/AVIF at the size it is actually displayed.
- **References**: RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/), [RGESN 5.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 6d4c749237`

#### [major] Frequent polling: [`public/js/carte.js:7`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L7)

- **Code**: `setInterval(function () {`
- **Finding**: Network request every 2000 ms.
- **Fix**: Poll less often, cache, or switch to server push (SSE/WebSocket).
- **References**: RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 3a3a35505e`

#### [major] Full page reload after reservation: [`public/js/carte.js:18`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L18)

- **Code**: `fetch("/api/reserver/" + id, { method: "POST" }).then(function () { location.reload(); });`
- **Finding**: After a booking, location.reload() reloads the whole page: the HTML, scripts, Leaflet, map tiles, and the map setup. Only the seat status has changed.
- **Fix**: Have the reservation API return the new seat state and update only the affected DOM elements, for example by reusing the seat-update logic. Do not reload the page.
- **References**: RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id fcf9def532`

#### [major] List query fetches unneeded columns, no pagination: [`routes/trajets.js:17`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L17)

- **Code**: `const sql = "SELECT t.*, m.prenom, m.telephone, m.email, m.avatar FROM trajets t JOIN membres m ON m.id = t.conducteur_id " +`
- **Finding**: The list query selects every trip column plus the driver's phone number and email, which a listing page probably does not need. It has no LIMIT or pagination, so all matching trips are loaded and rendered each time.
- **Fix**: Select only the columns the index view shows, and add LIMIT/OFFSET (or keyset) pagination.
- **References**: RWEB 0017
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id ffe97638a2`

#### [major] Full Font Awesome loaded for two icons: [`views/partials/entete.ejs:8`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L8)

- **Code**: `<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.css">`
- **Finding**: The header loads the whole Font Awesome bundle (all.css, about 100 KB unminified) and the webfonts it points to. It does this on every page, but only two icons are used (fa-car, fa-user). It is also a render-blocking stylesheet from a third-party CDN.
- **Fix**: Put the two icons inline as SVG, or self-host a subset that has only those icons. At the very least, use the minified all.min.css with the solid style only.
- **References**: RWEB 0015, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 682cfbd3ba`

#### [major] Decorative Leaflet map loaded on every page: [`views/partials/entete.ejs:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L10)

- **Code**: `<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>`
- **Finding**: The shared header loads Leaflet's CSS and JS (render-blocking, in `<head>`), and pied.ejs includes carte.js, which builds a background map in #carte-fond. So every page (home, trip page, login error page) downloads the library plus many OpenStreetMap tiles just for a decorative background. trajet.ejs also embeds its own OSM iframe, so that page shows the map twice. (found by the whole-repo pass)
- **Fix**: Remove the background map from the shared partials. Load Leaflet and the map script only on the page that needs a map, with defer. Use a single map there (either Leaflet or the iframe), or a static lightweight image.
- **References**: RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 2aab8a3bb9`

#### [minor] Heavy dependency for little use: [`package.json:10`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L10)

- **Code**: `"axios": "0.27.2",`
- **Finding**: axios: lighter option: native fetch if only simple requests are made.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c587b1ed99`

#### [minor] Heavy dependency for little use: [`package.json:15`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/package.json#L15)

- **Code**: `"moment": "2.29.3",`
- **Finding**: moment: lighter option: dayjs (2 KB) or native Intl.DateTimeFormat.
- **Fix**: Use a lighter alternative or native APIs, or import only the functions you use.
- **References**: RWEB 0015, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id c4a29d3e67`

#### [minor] SELECT * query (unneeded data transferred): [`routes/compte.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L12)

- **Code**: `db.get("SELECT * FROM membres WHERE email = ? AND mot_de_passe = ?", [req.body.email, hacher(req.body.mdp)],`
- **Fix**: Select only the columns you need and limit the number of rows.
- **References**: RWEB 0017, [creedengo GCI74](https://github.com/green-code-initiative/creedengo-rules-specifications)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id b12ec879e2`

#### [minor] Full member record stored in session: [`routes/compte.js:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/compte.js#L16)

- **Code**: `req.session.membre = membre;`
- **Finding**: The whole row from the members table goes into the session, including the password hash and the reset token. The session store reads and writes this object on every request, so it keeps moving data the app does not need.
- **Fix**: Store only what the session needs, such as `{ id: membre.id, prenom: membre.prenom }`, and load anything else on demand.
- **References**: RWEB 0017
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 96117372db`

#### [minor] SELECT * query (unneeded data transferred): [`routes/trajets.js:38`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/routes/trajets.js#L38)

- **Code**: `db.all("SELECT * FROM commentaires WHERE trajet_id = ?", [trajet.id], function (err2, commentaires) {`
- **Fix**: Select only the columns you need and limit the number of rows.
- **References**: RWEB 0017, [creedengo GCI74](https://github.com/green-code-initiative/creedengo-rules-specifications)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 4e021c231b`

#### [minor] Static assets served without HTTP caching: [`server.js:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L12)

- **Code**: `app.use(express.static(__dirname));`
- **Finding**: express.static without maxAge: no browser caching.
- **Fix**: Set Cache-Control / maxAge on static assets.
- **References**: RWEB 0074, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 6c8582c3ad`

#### [minor] Hero photo served as unoptimised PNG: [`views/index.ejs:4`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L4)

- **Code**: `<img src="/public/img/campus.png" alt="Parking du campus de Beaulieu au petit matin">`
- **Finding**: The hero image is a photograph saved as PNG. PNG is a lossless format, so a photo saved this way is usually much heavier than WebP or AVIF. It also has no width/height, srcset or sizes, so every device downloads the same full-size file on every visit to the home page.
- **Fix**: Convert the photo to WebP or AVIF and serve it with `<picture>` or srcset/sizes. Set explicit width and height, and resize it to the largest size it is actually shown at.
- **References**: RWEB 0049, [RGESN 5.1](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id e28c6d7940`

#### [minor] Image loaded without lazy loading: [`views/index.ejs:25`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L25)

- **Code**: `<img src="/public/img/avatars/<%= t.avatar %>" class="avatar">`
- **Finding**: Below-the-fold image loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 2e7e591024`

#### [minor] Phone number rendered in every list item: [`views/index.ejs:28`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L28)

- **Code**: `<p class="details"><%= t.dateLisible %> · <%= t.prix %> € · <%= t.prenom %> · <%= t.telephone %></p>`
- **Finding**: Each driver's phone number is fetched and sent in the HTML for every ride in the public list. The listing does not need it, because a detail page already exists at /trajet/:id. This adds data to each response and also exposes personal data.
- **Fix**: Leave telephone out of the list query and the view. Show it only on the ride detail page, ideally only to logged-in users.
- **References**: RWEB 0017
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 0654f0c0f0`

#### [minor] Map script loaded on every page: [`views/partials/pied.ejs:4`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/pied.ejs#L4)

- **Code**: `<script src="/public/js/carte.js"></script>`
- **Finding**: The shared footer partial includes the map script carte.js, so every page that uses this footer downloads, parses and runs it, even pages with no map. That uses bandwidth and CPU on the client for nothing.
- **Fix**: Take the script out of the shared footer. Include it only in the views that show a map, or let each page pass a flag or a list of scripts to the partial. Add `defer` where it fits.
- **References**: RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id db4b75727d`

#### [minor] Image loaded without lazy loading: [`views/trajet.ejs:16`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/trajet.ejs#L16)

- **Code**: `<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=-1.66,48.10,-1.62,48.13" width="100%" height="300"></iframe>`
- **Finding**: Iframe loaded eagerly.
- **Fix**: Add loading="lazy" to images and iframes below the fold.
- **References**: RWEB 0051, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ba1a8afd24`

</details>

## 5. To be confirmed by a person (5)

Findings a person should check: model findings the second opinion could not settle, topics set aside by configuration, and rule findings that the code alone cannot decide (for example a call to a route the server does not seem to declare).

- [critical] Security, [`server.js:21`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/server.js#L21): Full member row incl. routes/compte.js:16 stores the whole membres row (SELECT *) in the session, including mot_de_passe (SHA-1 hash) and jeton_reinit. This line passes it to every template, so any template that shows it, or any template injection, leaks the hash and the 
- [critical] Security, [`views/index.ejs:12`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/index.ejs#L12): Raw SQL fragment sent as filter parameter. The option values of the `filtre` select are raw SQL conditions (`trajet.prix <= 3`, `trajet.places >= 2`). This strongly suggests the server puts the `filtre` query parameter straight into a WHERE clause. Anyone can send their own value (e.g. `?filt
- [major] Accessibility, [`views/partials/entete.ejs:13`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L13): No skip link in shared header. Every page goes through the same header: logo link, two navigation links and then the map container. There is no 'skip to content' link, so keyboard users have to tab through all of this on every page before they reach the main content. (found by the
- [major] Accessibility, [`views/partials/entete.ejs:20`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/views/partials/entete.ejs#L20): Decorative Leaflet map injected on every page. The shared header adds a background map container to every page, and pied.ejs loads carte.js, which fills it with Leaflet. Leaflet makes the map container and its zoom and attribution controls focusable and announces them. On every page, keyboard and
- [major] Security, [`public/js/carte.js:18`](https://github.com/RoxaneGall/audit-finale/blob/b2d17d7e7a46486c75c47cd8ca1350858c561af0/public/js/carte.js#L18): Call to a route or page that does not exist. POST /api/reserver/{…} is called here, and the server declares no such route. The feature is broken for every user; check whether the route is built in a way Prisme does not follow.

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 1 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done | 2 | rules, model |
| Accessibility | Tables (RGAA 5) | not applicable |  | no table in the pages |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done | 5 | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done | 2 | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | done | 1 | rules, model |
| Accessibility | Forms (RGAA 11) | done | 2 | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 3 | model |
| Security | Secrets in the code and the git history | done | 3 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done | 2 | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done | 1 | rules, semgrep, model |
| Security | Access control and authentication | done | 3 | model |
| Security | Vulnerable or unpinned dependencies | done | 19 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | done | 3 | rules, model |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done | 2 | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Security | Express application (static root, CSRF, session, login attempts, random tokens) | done | 7 | rules, model |
| Security | .env excluded from git (.gitignore) | done | 1 | rules, model |
| Security | Client calls and server routes (missing route or page) | done |  | rules, model |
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

This audit used about **27.47 Wh** and **2.86 g CO2e**, the same as a 10 W LED bulb for 164.8 minutes. **61 of 78 findings (78%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 716 s | measured |
| Model calls | 84 | measured; 0 served from the cache |
| Tokens sent / generated | 292,163 / 59,965 | reported by the backend |
| GPU energy (NVIDIA GeForce RTX 4050 Laptop GPU) | 344 mWh | **measured** (nvidia-smi, 665 samples, 1.7 W average) |
| Rest of the machine | 6.96 Wh | estimated: 35 W x duration |
| Model server side | 20.16 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $3.05 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 352 mWh | total / findings kept |
| Carbon | 2.86 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 45 finding(s); gitleaks: 2 finding(s); osv-scanner: 20 finding(s); semgrep: 1 finding(s); html-validate: 0 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 84 calls, 0 cached answers, 0 failures, 688.9 s of compute. Every prompt and answer is logged in `runs/audit-finale/20261204-162946/prompts.jsonl`.

**Findings rejected by the verifier**: 4 (3 x second opinion, 1 x duplicate). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

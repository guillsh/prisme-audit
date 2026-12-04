# Audit report: audit-05-piscine

Generated on 2026-12-04 16:29 by Prisme (backend: **claude:opus**), commit `27b258a`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 1 | 2 | 3 | **A** (very good) |
| Security | 1 | 6 | 4 | 11 | **C** (needs work) |
| Green IT | 0 | 1 | 5 | 6 | **A** (very good) |
| **Total** | **1** | **8** | **11** | **20** | |

**Project overview** (explorer agent): Piscine des Tilleuls is a small Node.js (>=20) web app for a swimming pool. It shows opening hours and how busy the pool is (affluence), and lets swimmers book time slots (créneaux). It runs on Express 4 with a SQLite database through better-sqlite3. It uses helmet, compression, a CORS allow-list read from ORIGINES_AUTORISEES, and JWT authentication with bcrypt-hashed passwords. The server entry point is src/server.js, which listens on 127.0.0.1 and serves the static front end in public/ (index.html, mentions.html, js/app.js, css/style.css). It mounts the API routes from src/routes/auth.js (rate-limited POST /connexion) and src/routes/creneaux.js (GET listing with sorting and pagination, GET /affluence, and an authenticated POST booking that runs in a transaction). Configuration comes from .env (see .env.example), and the database is initialised by scripts/initialiser.js.

**Patches**: 8 written as diffs in `patches/`; 1 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 7 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 1 proven patch(es); `patches/all.diff` holds 2 patch(es), proven or to review, that parse and passed the checks; 5 wait for a person's approval (next section) and are in neither.

## Changes that need a person's approval

Prisme does not apply these alone: they install packages, touch secrets or configuration, or need other files to change too. Their patches are not in `proven.diff` nor `all.diff`. Read each card, run its commands, then check.

#### Upgrade 7 vulnerable package(s) in package.json

- **Files**: `package.json`, `package-lock.json`
- **Why**: compression 1.7.5, tar 6.2.1 (via bcrypt), body-parser 1.20.3 (via express), path-to-regexp 0.1.12 (via express), qs 6.13.0 (via express), @eslint/plugin-kit 0.2.8 (via eslint), on-headers 1.0.2 (via compression)
- **Commands**:

  ```sh
  npm install compression@^1.8.2
  # then add to package.json: "overrides": {"body-parser": "^1.20.9", "path-to-regexp": "^0.1.13", "qs": "^6.16.1", "@eslint/plugin-kit": "^0.3.4"} and run npm install again
  npm ls on-headers tar   # still old? upgrade the package that brings it
  npm audit
  npm test
  ```

- **Risk**: a new lock file pulls other versions too: run the app, not only the tests
- **How to check**: the dependency scan (osv-scanner or npm audit) no longer lists these packages; the tests pass
- **To undo**: `git checkout -- package.json package-lock.json && npm ci`
- Findings: `f34d7c5895`, `0f2cb9b568`, `b6de2d603c`, `d0cc630fad`, `a65d34e3e1`, `52001506d2`, `65c02f6ea8`

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): web application with server code; 4 server routes; authentication in the code. No severity adjusted; secrets are never adjusted.

### Top 10

1. **[critical] 7 vulnerable dependencies, worst: tar 6.2.1** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1). Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
2. **[major] Demo account with default password always created** (Security): [`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13). Only create the demo account in development or test, for example behind an explicit flag or a NODE_ENV check.
3. **[major] One swimmer can book all the places** (Security): [`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30). Add UNIQUE(creneau_id, nageur_id) to the reservations schema and return 409 when that rule is broken. You can also limit bookings per user and per day, and put a rate limiter on this route.
4. **[major] Image without a text alternative** (Accessibility): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
5. **[major] Post-booking refetch hits stale public cache** (Green IT): [`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52). Have the POST return the updated slot (id, places_restantes) and update only that `<li>` in the page. Don't reload the full list.
6. **[minor] Token trusted without checking the account** (Security): [`src/middleware/authentification.js:8`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/middleware/authentification.js#L8). In authentifier, check that req.utilisateur.id still exists in nageurs. Use a shorter token lifetime, or a token version or revocation field, and add the deletion job that the legal notice promises.
7. **[minor] Accessibility issue reported by html-validate** (Accessibility): [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53). Fix the markup according to the html-validate rule.
8. **[minor] Legal page drops shared header, navigation and footer** (Accessibility): [`public/mentions.html:10`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L10). Put the same header (logo and `<nav aria-label="Navigation principale">` with links pointing to index.html#horaires and the other sections), the same skip link and the same footer on mentions.html, ideally from a shared...
9. **[minor] Below-the-fold map image not lazy-loaded** (Green IT): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add loading="lazy" and decoding="async" to the img tag, so it is only fetched when it comes close to the viewport.
10. **[minor] Date formatter rebuilt on every call** (Green IT): [`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4). Create the formatter once at module level (const FORMAT_HEURE = new Intl.DateTimeFormat(...)) and reuse it. In the loop, format c.debut once into a local variable and use it for both the text and the aria-label.

### Top 3 per axis

- **Accessibility**: [major] Image without a text alternative ([`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)); [minor] Accessibility issue reported by html-validate ([`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53)); [minor] Legal page drops shared header, navigation and footer ([`public/mentions.html:10`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L10))
- **Security**: [critical] 7 vulnerable dependencies, worst: tar 6.2.1 ([`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)); [major] Demo account with default password always created ([`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13)); [major] One swimmer can book all the places ([`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30))
- **Green IT**: [major] Post-booking refetch hits stale public cache ([`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52)); [minor] Below-the-fold map image not lazy-loaded ([`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)); [minor] Date formatter rebuilt on every call ([`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4))

### What is done well

Good practices found in the code (none of them is contradicted by a finding of this report):

- Accessibility: Skip link to the main content (`public/index.html:11`)
- Accessibility: Visible focus style (:focus-visible) (`public/css/style.css:19`)
- Accessibility: Live region announces updates (aria-live) (`public/index.html:47`)
- Accessibility: Data tables with header cells or a caption (`public/index.html:31`)
- Accessibility: Form fields with associated labels (`public/index.html:55`)
- Accessibility: Every page declares its language (2 page(s)) (`public/index.html`)
- Security: Security headers set with helmet (`src/server.js:17`)
- Security: Login attempts limited (rate limiting) (`src/routes/auth.js:4`)
- Security: Passwords hashed with a slow, salted algorithm (bcrypt, Argon2, scrypt) (`src/routes/auth.js:18`)
- Security: Tokens verified with a fixed algorithm (JWT) (`src/middleware/authentification.js:8`)
- Security: CORS limited to a list of origins (`src/server.js:22`)
- Security: Request body size limited (`src/server.js:19`)
- Green IT: Responses compressed (compression middleware or gzip) (`src/server.js:18`)
- Green IT: Static files cached by the browser (`src/server.js:29`)
- Green IT: Scripts loaded without blocking the page (defer, async, module) (`public/index.html:8`)
- Green IT: Queries limited to the rows needed (LIMIT, pagination) (`src/routes/creneaux.js:14`)

### Quick wins (a few minutes each)

- [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1): Vulnerable dependency: tar 6.2.1. Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68): Image without a text alternative. Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1): Vulnerable dependency: body-parser 1.20.3. Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1): Vulnerable dependency: path-to-regexp 0.1.12. Upgrade express to a version that uses path-to-regexp 0.1.13 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1): Vulnerable dependency: qs 6.13.0. Upgrade express to a version that uses qs 6.16.1 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- [`package.json:18`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L18): Vulnerable dependency: compression 1.7.5. Upgrade compression to 1.8.2 or later (npm install compression@^1.8.2), then run the tests again.

**Estimated EcoIndex per page** (GreenIT.fr / CNUMR method applied to the source code, no browser; a lower bound, since JavaScript, external resources and files chosen at run time are not weighed, and a loop in a template counts once):

| Page | EcoIndex | Grade | DOM elements | Requests | Size | g CO2e / visit | cl water / visit |
|---|---:|:---:|---:|---:|---:|---:|---:|
| `public/index.html` | 92 | **A** | 70 | 6 | 8 KB | 1.16 | 1.74 |
| `public/mentions.html` | 97 | **A** | 13 | 2 | 2 KB | 1.06 | 1.59 |

**Coverage**: 13 code files read by the rules, 11 of 11 eligible files also read by the model; checked one by one: 2 HTML pages, 3 images, 1 form field, 8 links, 4 server routes, 1 CSS file. Details and skipped files at the end of the report.

**Footprint of this audit**: 16.60 Wh, 1.75 g CO2e, 52 model call(s); 11 of 20 findings found without the model. Details at the end of the report.

## 2. Accessibility (3 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Image without a text alternative | 1 | major | [RGAA 1.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#1.1), WCAG [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) (A) |
| Accessibility issue reported by html-validate | 1 | minor | [RGAA 8.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.2) |
| Legal page drops shared header, navigation and footer | 1 | minor |  |

<details open><summary><b>Findings</b></summary>

#### [major] Image without a text alternative: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: Image "img/plan.svg" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: [RGAA 1.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#1.1), WCAG [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) (A)
- **Severity**: major | **Source**: rule+html-validate | **Confidence**: high | `id e6dcbb1fee`

  Proven patch (the rule no longer fires on the patched copy, and no other check fails), [patches/e6dcbb1fee.diff](patches/e6dcbb1fee.diff):

  ```diff
  @@ -66,5 +66,5 @@
         <h2 id="titre-acces">Accès</h2>
         <p>12 avenue des Tilleuls · bus 21 et 64, arrêt « Piscine ».</p>
  -      <img src="img/plan.svg" width="480" height="300">
  +      <img src="img/plan.svg" width="480" height="300" alt="Plan d'accès à la piscine, 12 avenue des Tilleuls, près de l'arrêt « Piscine » des bus 21 et 64">Ce plan d'accès donne une information, donc il a besoin d'un texte alternatif qui décrit ce qu'il montre.
         <p>
           <a href="https://www.transports.example/lignes/21" rel="noopener noreferrer" target="_blank">
  ```

  Adds an alt attribute in French to the access map image, matching the page language. The map carries information, so alt="" would be wrong. The alt text restates where the pool is and the nearby bus stop. If the SVG shows more detail, such as parking or entrances, extend the alt text or add a text description next to the image. No changes are needed outside this line.

#### [minor] Accessibility issue reported by html-validate: [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53)

- **Code**: `<form id="form-creneau">`
- **Finding**: html-validate wcag/h32: `<form>` element must have a submit button
- **Fix**: Fix the markup according to the html-validate rule.
- **References**: [RGAA 8.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.2)
- **Severity**: minor | **Source**: html-validate | **Confidence**: high | `id 722ec95194`

#### [minor] Legal page drops shared header, navigation and footer: [`public/mentions.html:10`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L10)

- **Code**: `<main id="contenu">`
- **Finding**: public/index.html has a header with the logo, a main navigation menu, a skip link and a footer. public/mentions.html goes straight into `<main>` and has none of them: no banner, no navigation landmark, no footer. People using assistive technology lose the landmarks and menu they found on the home page. The only way to reach other sections is the 'Retour à l'accueil' link, so the two pages are not built the same way and the navigation is inconsistent (WCAG 3.2.3 / 2.4.5). (found by the whole-repo pass)
- **Fix**: Put the same header (logo and `<nav aria-label="Navigation principale">` with links pointing to index.html#horaires and the other sections), the same skip link and the same footer on mentions.html, ideally from a shared template so both pages stay identical.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 42d040b94c`

</details>

## 3. Security (11 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 7 | critical | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/); tar: [GHSA-23hp-3jrh-7fpw](https://github.com/advisories/GHSA-23hp-3jrh-7fpw) [GHSA-34x7-hfp2-rc4v](https://github.com/advisories/GHSA-34x7-hfp2-rc4v); body-parser: [GHSA-27r3-jxmh-p828](https://github.com/advisories/GHSA-27r3-jxmh-p828) [GHSA-v422-hmwv-36x6](https://github.com/advisories/GHSA-v422-hmwv-36x6); path-to-regexp: [GHSA-37ch-88jc-xwx2](https://github.com/advisories/GHSA-37ch-88jc-xwx2); qs: [GHSA-4mjr-xmp4-gh2g](https://github.com/advisories/GHSA-4mjr-xmp4-gh2g) [GHSA-6pq8-jhm2-2vcw](https://github.com/advisories/GHSA-6pq8-jhm2-2vcw); compression: [GHSA-vc2v-76pw-4v95](https://github.com/advisories/GHSA-vc2v-76pw-4v95); ... (each finding below) |
| Demo account with default password always created | 1 | major | [CWE-798](https://cwe.mitre.org/data/definitions/798.html) |
| One swimmer can book all the places | 1 | major | [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html) |
| No dependency lock file | 1 | minor | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/) |
| Token trusted without checking the account | 1 | minor | [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html) |

<details open><summary><b>Findings</b></summary>

#### [critical] Vulnerable dependency: tar 6.2.1: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `tar@6.2.1`
- **Finding**: tar 6.2.1: 22 known vulnerabilities, max CVSS 9.2 (GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-7c32-79xj-j3jp, GHSA-83g3-92jg-28cx, GHSA-8qq5-rm4j-mr97...). Version 8.0.2 fixes all of them. Transitive dependency, brought in by bcrypt. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-23hp-3jrh-7fpw](https://github.com/advisories/GHSA-23hp-3jrh-7fpw), [GHSA-34x7-hfp2-rc4v](https://github.com/advisories/GHSA-34x7-hfp2-rc4v), [GHSA-7c32-79xj-j3jp](https://github.com/advisories/GHSA-7c32-79xj-j3jp)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id f34d7c5895`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/f34d7c5895.diff](patches/f34d7c5895.diff):

  ```diff
  @@ -7,4 +7,7 @@
     "engines": {
       "node": ">=20"
  +  },
  +  "overrides": {
  +    "tar": "^8.0.2"
     },
     "scripts": {
  ```

  Adds an npm "overrides" entry so the tar package that bcrypt pulls in resolves to 8.0.2 or later, which fixes all 22 reported vulnerabilities. Also recommended in the "dependencies" section (not shown here): raise bcrypt to "^6.0.0", which ships prebuilt binaries and no longer depends on tar or @mapbox/node-pre-gyp. The bcrypt hash/compare API is the same, so callers need no changes. Then run "npm install" to generate package-lock.json and commit it, so the deployed server installs the same versions. Run the test suite afterwards and confirm with "npm ls tar" that no tar older than 8.0.2 is left.

#### [major] Vulnerable dependency: body-parser 1.20.3: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `body-parser@1.20.3`
- **Finding**: body-parser 1.20.3: 2 known vulnerabilities, max CVSS 7.5 (GHSA-27r3-jxmh-p828, GHSA-v422-hmwv-36x6). Version 1.20.9 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-27r3-jxmh-p828](https://github.com/advisories/GHSA-27r3-jxmh-p828), [GHSA-v422-hmwv-36x6](https://github.com/advisories/GHSA-v422-hmwv-36x6)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id 0f2cb9b568`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/0f2cb9b568.diff](patches/0f2cb9b568.diff):

  ```diff
  @@ -7,4 +7,7 @@
     "engines": {
       "node": ">=20"
  +  },
  +  "overrides": {
  +    "body-parser": "^1.20.9"
     },
     "scripts": {
  ```

  Adds an "overrides" entry in package.json so that express uses body-parser 1.20.9 or a later 1.x version. This fixes GHSA-27r3-jxmh-p828 and GHSA-v422-hmwv-36x6 and keeps the express 4 API the same. If body-parser is also listed under "dependencies", its range there must also be raised to ^1.20.9, or npm will report a conflict with the override. After that, run npm install, commit the new package-lock.json so the server installs the same versions, and run the tests again. Upgrading express to a version that already depends on body-parser 1.20.9 or later is another option, and the override can then be removed.

#### [major] Vulnerable dependency: path-to-regexp 0.1.12: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `path-to-regexp@0.1.12`
- **Finding**: path-to-regexp 0.1.12: 1 known vulnerability, max CVSS 7.5 (GHSA-37ch-88jc-xwx2). Version 0.1.13 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses path-to-regexp 0.1.13 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-37ch-88jc-xwx2](https://github.com/advisories/GHSA-37ch-88jc-xwx2)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id b6de2d603c`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/b6de2d603c.diff](patches/b6de2d603c.diff):

  ```diff
  @@ -7,4 +7,9 @@
     "engines": {
       "node": ">=20"
  +  },
  +  "overrides": {
  +    "express": {
  +      "path-to-regexp": "~0.1.13"
  +    }
     },
     "scripts": {
  ```

  Adds an "overrides" entry so npm installs path-to-regexp 0.1.13 or a later 0.1.x release under express, which fixes GHSA-37ch-88jc-xwx2. Staying on the 0.1.x line keeps the Express 4 routing API working. Upgrading express to a 4.x release that already depends on path-to-regexp >= 0.1.13 is also a valid fix, and the override can be removed once that is done. Run `npm install`, commit the new package-lock.json so the deployed server resolves the same versions, and run the tests again.

#### [major] Vulnerable dependency: qs 6.13.0: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `qs@6.13.0`
- **Finding**: qs 6.13.0: 5 known vulnerabilities, max CVSS 6.3 (GHSA-4mjr-xmp4-gh2g, GHSA-6pq8-jhm2-2vcw, GHSA-6rw7-vpxm-498p, GHSA-q8mj-m7cp-5q26, GHSA-w7fw-mjwx-w883). Version 6.16.1 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses qs 6.16.1 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-4mjr-xmp4-gh2g](https://github.com/advisories/GHSA-4mjr-xmp4-gh2g), [GHSA-6pq8-jhm2-2vcw](https://github.com/advisories/GHSA-6pq8-jhm2-2vcw), [GHSA-6rw7-vpxm-498p](https://github.com/advisories/GHSA-6rw7-vpxm-498p)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id d0cc630fad`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/d0cc630fad.diff](patches/d0cc630fad.diff):

  ```diff
  @@ -7,4 +7,7 @@
     "engines": {
       "node": ">=20"
  +  },
  +  "overrides": {
  +    "qs": "^6.16.1"
     },
     "scripts": {
  ```

  Adds an npm "overrides" entry so every copy of qs, including the one pulled in through express, resolves to 6.16.1 or later. This fixes all five listed advisories. If package.json already has an "overrides" block further down, merge the qs entry into it so the key isn't duplicated. Run "npm install" to create package-lock.json, then commit the lock file. Check the result with "npm ls qs" and run the test suite again.

#### [major] Vulnerable dependency: compression 1.7.5: [`package.json:18`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L18)

- **Code**: `compression@1.7.5`
- **Finding**: compression 1.7.5: 1 known vulnerability, max CVSS 7.5 (GHSA-vc2v-76pw-4v95). Version 1.8.2 fixes all of them. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade compression to 1.8.2 or later (npm install compression@^1.8.2), then run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-vc2v-76pw-4v95](https://github.com/advisories/GHSA-vc2v-76pw-4v95)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id a65d34e3e1`

  Suggested patch, to apply only after a person's approval (see that section) (the rule cannot be re-run on this file alone), [patches/a65d34e3e1.diff](patches/a65d34e3e1.diff):

  ```diff
  @@ -16,5 +16,5 @@
       "bcrypt": "5.1.1",
       "better-sqlite3": "11.7.0",
  -    "compression": "1.7.5",
  +    "compression": "1.8.2",
       "express": "4.21.2",
       "express-rate-limit": "7.4.1",
  ```

  Pins compression to 1.8.2, which fixes GHSA-vc2v-76pw-4v95. Keeps the exact-version style used by the other dependencies, so the deployed server gets the same version. The 1.x API is unchanged, so the existing app.use(compression()) call keeps working. Run npm install to update node_modules, then npm test. Commit the generated package-lock.json so builds resolve the same versions everywhere.

#### [major] Demo account with default password always created: [`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13)

- **Code**: `.run("demo@tilleuls.example", "$2b$12$Q9Zx0n0pM2s7mJbq3b3C1eS1wGq7l0JxWvZ7uS0kq5fJ3o9bX7H2u");`
- **Finding**: The init script always inserts a demo account. Its bcrypt hash is hard-coded, and line 1 says the password is a known default ("demo...", "à changer"). Nothing checks which environment the script runs in, so if it runs against a production database, anyone who knows or guesses the default password can log in as demo@tilleuls.example. The hash itself is also in the source code, which allows offline cracking.
- **Fix**: Only create the demo account in development or test, for example behind an explicit flag or a NODE_ENV check. Otherwise, read the demo password from an environment variable or generate a random one at setup time and hash it then. Also remove the hard-coded hash from the code and the password hint from the comment.
- **References**: [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 442d70fb64`

#### [major] One swimmer can book all the places: [`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30)

- **Code**: `db.prepare("INSERT INTO reservations (creneau_id, nageur_id) VALUES (?, ?)").run(creneauId, nageurId);`
- **Finding**: The reservations table in scripts/initialiser.js has no UNIQUE(creneau_id, nageur_id) rule. The booking transaction also never checks whether this swimmer already holds the slot. The booking route has no rate limit, unlike the login route in auth.js. So one logged-in account can call POST /api/creneaux/:id/reservation over and over until places_restantes reaches 0, which blocks every other swimmer. (found by the whole-repo pass)
- **Fix**: Add UNIQUE(creneau_id, nageur_id) to the reservations schema and return 409 when that rule is broken. You can also limit bookings per user and per day, and put a rate limiter on this route.
- **References**: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html)
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id e63e1194d4`

  Suggested patch (model finding, no rule to run again; review it), [patches/e63e1194d4.diff](patches/e63e1194d4.diff):

  ```diff
  @@ -25,15 +25,25 @@
   
   const reserver = db.transaction(function (creneauId, nageurId) {
  +  const existe = db.prepare("SELECT 1 FROM reservations WHERE creneau_id = ? AND nageur_id = ?").get(creneauId, nageurId);
  +  if (existe) return "deja";
     const maj = db.prepare("UPDATE creneaux SET places_restantes = places_restantes - 1 WHERE id = ? AND places_restantes > 0")
       .run(creneauId);
  -  if (maj.changes === 0) return false;
  +  if (maj.changes === 0) return "complet";
     db.prepare("INSERT INTO reservations (creneau_id, nageur_id) VALUES (?, ?)").run(creneauId, nageurId);
  -  return true;
  +  return "ok";
   });
   
  -router.post("/:id/reservation", authentifier, function (req, res) {
  +router.post("/:id************", authentifier, function (req, res) {
     const id = Number(req.params.id);
     if (!Number.isInteger(id)) return res.status(400).json({ erreur: "Créneau invalide" });
  -  if (!reserver(id, req.utilisateur.id)) return res.status(409).json({ erreur: "Créneau complet" });
  +  let resultat;
  +  try {
  +    resultat = reserver(id, req.utilisateur.id);
  +  } catch (err) {
  +    if (err && err.code === "SQLITE_CONSTRAINT_UNIQUE") return res.status(409).json({ erreur: "Créneau déjà réservé" });
  +    throw err;
  +  }
  +  if (resultat === "deja") return res.status(409).json({ erreur: "Créneau déjà réservé" });
  +  if (resultat === "complet") return res.status(409).json({ erreur: "Créneau complet" });
     res.status(201).json({ ok: true });
   });
  ```

  The booking transaction now checks whether the swimmer already holds the slot before it lowers places_restantes. If so it returns 409 "Créneau déjà réservé", and the route keeps its URL and its 201/409 responses. A UNIQUE constraint violation is also caught and turned into the same 409, so the database constraint can back up the check. Outside these lines: add UNIQUE(creneau_id, nageur_id) to the reservations table in scripts/initialiser.js. Existing databases need a migration that removes duplicate rows and then creates a UNIQUE index on (creneau_id, nageur_id). Optionally, add an express-rate-limit limiter to this route, set up like the one in src/routes/auth.js.

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/)
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

#### [minor] Vulnerable dependency: @eslint/plugin-kit 0.2.8: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `@eslint/plugin-kit@0.2.8`
- **Finding**: @eslint/plugin-kit 0.2.8: 1 known vulnerability, max CVSS 2.3 (GHSA-xffm-g5w8-qvg7). Version 0.3.4 fixes all of them. Transitive dependency, brought in by eslint. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade eslint to a version that uses @eslint/plugin-kit 0.3.4 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-xffm-g5w8-qvg7](https://github.com/advisories/GHSA-xffm-g5w8-qvg7)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 52001506d2`

#### [minor] Vulnerable dependency: on-headers 1.0.2: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `on-headers@1.0.2`
- **Finding**: on-headers 1.0.2: 1 known vulnerability, max CVSS 3.4 (GHSA-76c9-3jph-rj3q). Version 1.1.0 fixes all of them. Transitive dependency, brought in by compression. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade compression to a version that uses on-headers 1.1.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/), [GHSA-76c9-3jph-rj3q](https://github.com/advisories/GHSA-76c9-3jph-rj3q)
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 65c02f6ea8`

#### [minor] Token trusted without checking the account: [`src/middleware/authentification.js:8`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/middleware/authentification.js#L8)

- **Code**: `req.utilisateur = jwt.verify(jeton, process.env.JWT_SECRET, { algorithms: ["HS256"] });`
- **Finding**: auth.js issues tokens that last 30 days. The middleware only checks the signature and never looks up the swimmer in the nageurs table. mentions.html promises that accounts are deleted after one year of inactivity, but nothing in the code does this. Even if an account is deleted or blocked, its token keeps working, and bookings can be made for a nageur_id that no longer exists. (found by the whole-repo pass)
- **Fix**: In authentifier, check that req.utilisateur.id still exists in nageurs. Use a shorter token lifetime, or a token version or revocation field, and add the deletion job that the legal notice promises.
- **References**: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html)
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 7425e72ecd`

</details>

## 4. Green IT (6 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Post-booking refetch hits stale public cache | 1 | major | RWEB 0072, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Below-the-fold map image not lazy-loaded | 1 | minor | RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Date formatter rebuilt on every call | 1 | minor | RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Same DOM element looked up repeatedly | 1 | minor | [creedengo GCI11](https://github.com/green-code-initiative/creedengo-rules-specifications), RWEB 0057 |
| Polling continues while the tab is hidden | 1 | minor | RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| SQL statements recompiled on every request | 1 | minor | RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |

<details open><summary><b>Findings</b></summary>

#### [major] Post-booking refetch hits stale public cache: [`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52)

- **Code**: `chargerCreneaux();`
- **Finding**: After a booking, the client fetches the whole slot list again to update the remaining places. The server sends that list with `Cache-Control: public, max-age=60` (creneaux.js line 16), so the browser can answer the refetch from its cache with the old counts. The request and the DOM rebuild then cost resources and the user still sees stale data. The POST also returns only `{ ok: true }` (creneaux.js line 38), so the client has nothing it can use to update just the one slot it booked. (found by the whole-repo pass)
- **Fix**: Have the POST return the updated slot (id, places_restantes) and update only that `<li>` in the page. Don't reload the full list. Give the list a short private cache or `no-cache` with an ETag so a refresh revalidates instead of returning stale data.
- **References**: RWEB 0072, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id dc6c184821`

  Suggested patch (the patched file does not parse (JavaScript syntax error: Node.js v22.23.5)), [patches/dc6c184821.diff](patches/dc6c184821.diff):

  ```diff
  @@ -50,5 +50,12 @@
     document.getElementById("texte-affluence").textContent =
       reponse.ok ? "Créneau réservé." : "Ce créneau n'est plus disponible.";
  -  chargerCreneaux();
  +  const donnees = await reponse.json().catch(function () { return null; });
  +  const creneau = donnees && donnees.creneau;
  +  const li = document.querySelector('#liste-creneaux li[data-id="' + CSS.escape(String(id)) + '"]');
  +  if (creneau && li) {
  +    const texte = li.querySelector("span");
  +    texte.textContent = texte.textContent.replace(/\d+ places $/, creneau.places_restantes + " places ");
  +  }
  +}
   }
   
  ```

  After a booking, the page now updates only the booked slot's place count from the POST response instead of reloading the whole slot list. In chargerCreneaux (public/js/app.js), add `li.dataset.id = c.id;` after `li.className = "creneau";` so the slot's `<li>` can be found. In creneaux.js line 38, return `{ ok: true, creneau: { id, places_restantes } }` with the updated count (also send `creneau` on the "no longer available" error if possible). In creneaux.js line 16, replace `public, max-age=60` with `private, no-cache` and send an ETag (Express's default ETag on res.json is enough), so a refresh checks with the server instead of showing old counts. The `{ ok: true }` field stays, so other callers keep working.

#### [minor] Below-the-fold map image not lazy-loaded: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: The access map sits in the last section of the page, so the first screen doesn't need it. Without loading="lazy", the browser downloads it immediately on every visit, even when the visitor never scrolls down to it.
- **Fix**: Add loading="lazy" and decoding="async" to the img tag, so it is only fetched when it comes close to the viewport.
- **References**: RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a605da364c`

#### [minor] Date formatter rebuilt on every call: [`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4)

- **Code**: `return new Intl.DateTimeFormat("fr-FR", { weekday: "long", hour: "2-digit", minute: "2-digit" }).format(new Date(iso));`
- **Finding**: Every call to formaterHeure creates a new Intl.DateTimeFormat object, and creating one is costly. The loop in chargerCreneaux calls it twice for each slot (lines 28 and 32), so the same formatter is built 2×N times and each date is formatted twice.
- **Fix**: Create the formatter once at module level (const FORMAT_HEURE = new Intl.DateTimeFormat(...)) and reuse it. In the loop, format c.debut once into a local variable and use it for both the text and the aria-label.
- **References**: RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 80461b3a6e`

#### [minor] Same DOM element looked up repeatedly: [`public/js/app.js:11`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L11)

- **Code**: `document.getElementById("texte-affluence").textContent = presents + " nageurs sur " + capacite + " places";`
- **Finding**: "texte-affluence" is looked up 3 times in the DOM.
- **Fix**: Keep the element in a variable instead of querying it every time.
- **References**: [creedengo GCI11](https://github.com/green-code-initiative/creedengo-rules-specifications), RWEB 0057
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id cd5fe742fb`

#### [minor] Polling continues while the tab is hidden: [`public/js/app.js:58`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L58)

- **Code**: `setInterval(chargerAffluence, 60 * 1000);`
- **Finding**: The page asks the server for the attendance count every minute, forever, even when the tab is in the background or nobody is looking at it. This causes network requests and server load for nothing.
- **Fix**: Pause the polling when document.visibilityState is 'hidden' (listen for the visibilitychange event), and refresh once when the tab becomes visible again. You could also use server-sent events, or a longer interval with an ETag/304 response.
- **References**: RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 52ad7af8bf`

#### [minor] SQL statements recompiled on every request: [`src/routes/creneaux.js:21`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L21)

- **Code**: `const { presents, capacite } = db.prepare("SELECT presents, capacite FROM affluence WHERE id = 1").get();`
- **Finding**: src/routes/auth.js prepares its statement once when the module loads (line 9, `parEmail`). creneaux.js doesn't do this. It calls db.prepare() inside every handler: the slot list (lines 12-14), the occupancy query here, and both statements in the reservation transaction (lines 27 and 30). So SQLite parses and plans the same SQL again on every call. The occupancy endpoint is polled every minute by every open tab (app.js line 58), so this extra CPU work adds up. (found by the whole-repo pass)
- **Fix**: Follow the pattern in auth.js: prepare the occupancy, UPDATE and INSERT statements once at module level. For the list, prepare one statement per allowed sort column ahead of time (TRI has only 3 values) and choose the right one at request time.
- **References**: RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id e1ae65d402`

</details>

## 5. To be confirmed by a person (3)

Findings a person should check: model findings the second opinion could not settle, topics set aside by configuration, and rule findings that the code alone cannot decide (for example a call to a route the server does not seem to declare).

- [major] Security, [`public/js/app.js:42`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L42): Call to a route or page that does not exist. The code sends the user to connexion.html, and no such page exists in the repository. The feature is broken for every user; check whether the route is built in a way Prisme does not follow.
- [major] Security, [`src/routes/auth.js:8`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/auth.js#L8): Login rate limit is shared by all users. src/server.js only listens on 127.0.0.1, so the app runs behind a reverse proxy, but it never sets 'trust proxy'. Every request then shows up with req.ip = 127.0.0.1, so the 10 tries per 15 minutes in auth.js are counted for everyone together. Any vi
- [minor] Security, [`src/routes/creneaux.js:36`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L36): Past slots can still be booked. The list route only shows slots where debut >= datetime('now'), and app.js only offers those. The booking route trusts any whole-number id and does not check the date again. A request made by hand can therefore book a slot that has already started or

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 1 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done |  | rules, model |
| Accessibility | Tables (RGAA 5) | done |  | rules, model |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done |  | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done |  | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | not applicable |  | no iframe |
| Accessibility | Forms (RGAA 11) | done |  | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 1 | model |
| Security | Secrets in the code and the git history | done | 1 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done |  | rules, semgrep, model |
| Security | Access control and authentication | done | 2 | model |
| Security | Vulnerable or unpinned dependencies | done | 8 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | not applicable |  | no script or stylesheet loaded from another domain |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done |  | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Security | Express application (static root, CSRF, session, login attempts, random tokens) | done |  | rules, model |
| Security | .env excluded from git (.gitignore) | done |  | rules, model |
| Security | Client calls and server routes (missing route or page) | done |  | rules, model |
| Green IT | Images: weight, format, size | done |  | rules, model |
| Green IT | Lazy loading and autoplay | done |  | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done | 1 | rules, eslint, model |
| Green IT | Compression and browser caching | done |  | rules, model |
| Green IT | Dependency and font weight | done |  | rules, model |
| Green IT | Page weight (EcoIndex) | done |  | rules, model |

- **Files in the repo**: 19, of which 13 are code or configuration.
- **Read by the deterministic rules**: 13 files (HTML, CSS, JS/TS, Python, configuration).
- **External tools run**: gitleaks, osv-scanner, semgrep, html-validate, eslint.
- **Read by the model**: 11 of 11 eligible files (22 chunks of 150 lines out of 22).
  - Router: 71 of 143 checklist questions asked (a question is only asked when the excerpt contains what it is about).
  - Whole-repo pass (problems across files): accessibility done, security done, green IT done.
  - Multi-file context: 4 chunks sent with the definitions they call elsewhere (imports, middlewares).
- **Test code** (1 files): read by the rules and tools, not by the model. Accessibility, green IT and http:// link findings are dropped there (nothing is served to users); security findings are lowered one level and grouped per file.
- **Elements checked one by one**: 2 HTML pages, 3 images, 1 form field, 8 links, 4 server routes, 1 CSS file, 3 image files, 1 dependency manifest.

## 7. Footprint of this audit

This audit used about **16.60 Wh** and **1.75 g CO2e**, the same as a 10 W LED bulb for 99.6 minutes. **11 of 20 findings (55%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 404 s | measured |
| Model calls | 52 | measured; 0 served from the cache |
| Tokens sent / generated | 167,800 / 31,067 | reported by the backend |
| GPU energy (NVIDIA GeForce RTX 4050 Laptop GPU) | 194 mWh | **measured** (nvidia-smi, 376 samples, 1.7 W average) |
| Rest of the machine | 3.93 Wh | estimated: 35 W x duration |
| Model server side | 12.48 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $1.66 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 830 mWh | total / findings kept |
| Carbon | 1.75 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 4 finding(s); gitleaks: 0 finding(s); osv-scanner: 7 finding(s); semgrep: 0 finding(s); html-validate: 2 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 52 calls, 0 cached answers, 0 failures, 372.9 s of compute. Every prompt and answer is logged in `runs/audit-05-piscine/20261204-162957/prompts.jsonl`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

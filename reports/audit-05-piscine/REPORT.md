# Audit report: audit-05-piscine

Generated on 2026-12-04 15:41 by Prisme (backend: **claude:opus**), commit `27b258a`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 1 | 1 | 2 | **A** (very good) |
| Security | 1 | 6 | 3 | 10 | **C** (needs work) |
| Green IT | 0 | 1 | 5 | 6 | **A** (very good) |
| **Total** | **1** | **8** | **9** | **18** | |

**Project overview** (explorer agent): Piscine des Tilleuls is a small Node.js (>=20, CommonJS) web app for a public swimming pool. It shows opening hours and how busy the pool is right now, and lets signed-in swimmers book time slots. The Express server (src/server.js) adds helmet, compression, a 100kb JSON body limit and a hand-written CORS allowlist read from ORIGINES_AUTORISEES. It serves the static French front end in public/ (index.html, mentions.html, js/app.js, css/style.css, SVG images) with a 7-day cache, and mounts the API routers under /api (auth router at a partly hidden path, plus /api/creneaux). Data lives in SQLite through better-sqlite3 (src/db.js, seeded by scripts/initialiser.js). Authentication uses bcrypt password hashes, a JWT (jsonwebtoken is the likely package, though its name is masked in package.json) checked by src/middleware/authentification.js, and express-rate-limit. Bookings use a database transaction that lowers places_restantes and inserts a row into reservations.

**Patches**: 8 written as diffs in `patches/`; 1 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 7 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 1 proven patch(es); `patches/all.diff` holds 3 patch(es), proven or to review, that parse and passed the checks.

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

**Threat model** (inferred from the code): web application with server code; 4 server routes; authentication in the code. Severity adjusted for 1 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] 7 vulnerable dependencies, worst: tar 6.2.1** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1). Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
2. **[major] Demo account with fixed credentials always created** (Security): [`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13). Only create the demo account in development, for example when NODE_ENV !== 'production'.
3. **[major] Unlimited bookings per swimmer on one slot** (Security): [`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30). Add UNIQUE(creneau_id, nageur_id) to the reservations schema. Inside the transaction, check for an existing booking (or catch the constraint error) before decrementing places_restantes.
4. **[major] Image without a text alternative** (Accessibility): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
5. **[major] Post-booking reload served stale from cache** (Green IT): [`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52). Option 1: after a 201, update the slot's places_restantes in the DOM directly instead of reloading the list. Option 2: send the booking response with the updated slot.
6. **[minor] Accessibility issue reported by html-validate** (Accessibility): [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53). Fix the markup according to the html-validate rule.
7. **[minor] No dependency lock file** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1). Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
8. **[minor] Below-the-fold map image loaded eagerly** (Green IT): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add loading="lazy" and decoding="async" to the image, e.g. `<img src="img/plan.svg" width="480" height="300" loading="lazy" decoding="async" alt="Plan d'accès">`, and make sure the SVG is minified.
9. **[minor] Date formatter rebuilt on every call** (Green IT): [`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4). Create the formatter once at module level (const FORMAT_HEURE = new Intl.DateTimeFormat(...)) and use FORMAT_HEURE.format(...).
10. **[minor] Same DOM element looked up repeatedly** (Green IT): [`public/js/app.js:11`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L11). Keep the element in a variable instead of querying it every time.

### Top 3 per axis

- **Accessibility**: [major] Image without a text alternative ([`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)); [minor] Accessibility issue reported by html-validate ([`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53))
- **Security**: [critical] 7 vulnerable dependencies, worst: tar 6.2.1 ([`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)); [major] Demo account with fixed credentials always created ([`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13)); [major] Unlimited bookings per swimmer on one slot ([`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30))
- **Green IT**: [major] Post-booking reload served stale from cache ([`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52)); [minor] Below-the-fold map image loaded eagerly ([`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)); [minor] Date formatter rebuilt on every call ([`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4))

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

**Footprint of this audit**: 7.81 Wh, 0.68 g CO2e, 17 model call(s); 11 of 18 findings found without the model. Details at the end of the report.

## 2. Accessibility (2 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Image without a text alternative | 1 | major | [RGAA 1.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#1.1), WCAG [1.1.1](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content) (A) |
| Accessibility issue reported by html-validate | 1 | minor | [RGAA 8.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.2) |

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
  +      <img src="img/plan.svg" width="480" height="300" alt="Plan d'accès : piscine municipale des Tilleuls au 12 avenue des Tilleuls, près de l'arrêt « Piscine » des bus 21 et 64">
         <p>
           <a href="https://www.transports.example/lignes/21" rel="noopener noreferrer" target="_blank">
  ```

  The access map gives real information, so it isn't decorative. I gave it a French alt text that states its content: the pool's address and the nearby bus stop (lines 21 and 64). If the map shows more, such as walking routes or parking, add that to the alt text or as text next to the image. Nothing else needs to change.

#### [minor] Accessibility issue reported by html-validate: [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53)

- **Code**: `<form id="form-creneau">`
- **Finding**: html-validate wcag/h32: `<form>` element must have a submit button
- **Fix**: Fix the markup according to the html-validate rule.
- **References**: [RGAA 8.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#8.2)
- **Severity**: minor | **Source**: html-validate | **Confidence**: high | `id 722ec95194`

</details>

## 3. Security (10 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 7 | critical | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/); tar: [GHSA-23hp-3jrh-7fpw](https://github.com/advisories/GHSA-23hp-3jrh-7fpw) [GHSA-34x7-hfp2-rc4v](https://github.com/advisories/GHSA-34x7-hfp2-rc4v); body-parser: [GHSA-27r3-jxmh-p828](https://github.com/advisories/GHSA-27r3-jxmh-p828) [GHSA-v422-hmwv-36x6](https://github.com/advisories/GHSA-v422-hmwv-36x6); path-to-regexp: [GHSA-37ch-88jc-xwx2](https://github.com/advisories/GHSA-37ch-88jc-xwx2); qs: [GHSA-4mjr-xmp4-gh2g](https://github.com/advisories/GHSA-4mjr-xmp4-gh2g) [GHSA-6pq8-jhm2-2vcw](https://github.com/advisories/GHSA-6pq8-jhm2-2vcw); compression: [GHSA-vc2v-76pw-4v95](https://github.com/advisories/GHSA-vc2v-76pw-4v95); ... (each finding below) |
| Demo account with fixed credentials always created | 1 | major | [CWE-798](https://cwe.mitre.org/data/definitions/798.html) |
| Unlimited bookings per swimmer on one slot | 1 | major | [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html) |
| No dependency lock file | 1 | minor | [OWASP A03:2025 Software Supply Chain Failures](https://owasp.org/Top10/) |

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

  I added an npm "overrides" entry so every copy of tar, including the one bcrypt pulls in, resolves to 8.0.2 or later, which fixes all 22 advisories. I haven't checked that bcrypt's older build tool works with tar 8, so the next step is the test: run `npm install`, then confirm bcrypt still loads and hashes passwords by running the tests. A cleaner option is to raise bcrypt to "^6.0.0" in "dependencies" (not shown here), because bcrypt 6 no longer depends on tar at all; the override can then stay as a safety net. Then commit the generated package-lock.json so the deployed server gets the same versions.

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

  I added an npm "overrides" entry so express's transitive body-parser dependency resolves to 1.20.9 or later, which fixes GHSA-27r3-jxmh-p828 and GHSA-v422-hmwv-36x6. The range stays within 1.x, so express gets the same body-parser API and the app should keep working. I could only see lines 1–11, so if package.json already has an "overrides" block, add the body-parser entry there instead of creating a second one. Outside the replaced lines: run "npm install" to create package-lock.json and commit it so the deployed server gets the same versions. Then run "npm ls body-parser" to confirm 1.20.9 or later, and run the tests again. As an alternative, you could upgrade express to a release that already ships body-parser 1.20.9 or later.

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
  +      "path-to-regexp": "^0.1.13"
  +    }
     },
     "scripts": {
  ```

  I added an npm "overrides" entry that makes the path-to-regexp inside express resolve to 0.1.13 or a later 0.1.x, which fixes GHSA-37ch-88jc-xwx2. The override only applies inside express 4, so other packages that use path-to-regexp 6 or 8 are not affected. You could also raise the "express" range in dependencies to a 4.x release that already requires path-to-regexp 0.1.13, but I can't see that line in this excerpt. After the change, run "npm install" to create package-lock.json and commit it, so the deployed server gets the same versions. Then run "npm ls path-to-regexp" to check that only 0.1.13 or later is installed, and run the tests again. No application code or route definitions need to change.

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

  I added an "overrides" entry so npm installs qs 6.16.1 or later (the version that fixes all 5 advisories) under express, without changing anything else. If package.json already has an "overrides" key further down, put "qs": "^6.16.1" in that key instead, because duplicate JSON keys aren't allowed. You can also raise express in "dependencies" to a release whose own qs range already allows 6.16.1 or later. Outside these lines: run npm install, then npm ls qs to check that every copy is 6.16.1 or later. Commit the package-lock.json it creates so the server installs the same versions. Then run the tests again.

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

  I pinned compression to exactly 1.8.2, which fixes GHSA-vc2v-76pw-4v95. Using an exact version matches how the other dependencies are written and stops npm from picking a different version on the server. Version 1.8.x keeps the same middleware API, so calls like app.use(compression()) don't need to change. Outside this file, run npm install so node_modules gets updated. It's worth committing the package-lock.json it creates so every install gets the same versions. After that, run npm test again.

#### [major] Demo account with fixed credentials always created: [`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13)

- **Code**: `.run("demo@tilleuls.example", "$2b$12$Q9Zx0n0pM2s7mJbq3b3C1eS1wGq7l0JxWvZ7uS0kq5fJ3o9bX7H2u");`
- **Finding**: The script always creates a demo account with a hard-coded email and password hash, in every environment. Line 1 says the password starts with "demo" and should be changed, so it is probably weak and shared. If this script runs in production, it leaves a default login that anyone who has seen the repository or its documentation can guess. The bcrypt hash cannot be reversed directly, but a weak password can still be cracked offline or guessed.
- **Fix**: Only create the demo account in development, for example when NODE_ENV !== 'production'. Alternatively, read the demo password from an environment variable or generate a random one at setup time, hash it then, and require a password change on first login.
- **References**: [CWE-798](https://cwe.mitre.org/data/definitions/798.html)
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 442d70fb64`

#### [major] Unlimited bookings per swimmer on one slot: [`src/routes/creneaux.js:30`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L30)

- **Code**: `db.prepare("INSERT INTO reservations (creneau_id, nageur_id) VALUES (?, ?)").run(creneauId, nageurId);`
- **Finding**: The reservations table created in scripts/initialiser.js has no UNIQUE(creneau_id, nageur_id) constraint, and the booking transaction never checks for an existing booking. A logged-in user can repeat POST /api/creneaux/:id/reservation until places_restantes reaches 0 and take every place in a slot. (found by the whole-repo pass)
- **Fix**: Add UNIQUE(creneau_id, nageur_id) to the reservations schema. Inside the transaction, check for an existing booking (or catch the constraint error) before decrementing places_restantes.
- **References**: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/), [CWE-862](https://cwe.mitre.org/data/definitions/862.html)
- **OWASP cheat sheet**: [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id e63e1194d4`

  Suggested patch (model finding, no rule to run again; review it), [patches/e63e1194d4.diff](patches/e63e1194d4.diff):

  ```diff
  @@ -25,15 +25,19 @@
   
   const reserver = db.transaction(function (creneauId, nageurId) {
  +  const existante = db.prepare("SELECT 1 FROM reservations WHERE creneau_id = ? AND nageur_id = ?").get(creneauId, nageurId);
  +  if (existante) return "deja";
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
  +  const resultat = reserver(id, req.utilisateur.id);
  +  if (resultat === "deja") return res.status(409).json({ erreur: "Vous avez déjà réservé ce créneau" });
  +  if (resultat !== "ok") return res.status(409).json({ erreur: "Créneau complet" });
     res.status(201).json({ ok: true });
   });
  ```

  I fixed this in two places. Inside the transaction, the code now checks for an existing booking by the same swimmer on the same slot before taking a place. If one exists it returns 409 and places_restantes stays the same. The function now returns a status word ("ok", "deja" or "complet") instead of true/false, and its only caller, the POST route, is updated in this same replacement. One change is needed outside these lines: add UNIQUE(creneau_id, nageur_id) to the reservations CREATE TABLE in scripts/initialiser.js. For existing databases, also run CREATE UNIQUE INDEX IF NOT EXISTS reservations_creneau_nageur ON reservations(creneau_id, nageur_id) after removing any duplicate bookings.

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

</details>

## 4. Green IT (6 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Post-booking reload served stale from cache | 1 | major | RWEB 0072, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Below-the-fold map image loaded eagerly | 1 | minor | RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Date formatter rebuilt on every call | 1 | minor | RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Same DOM element looked up repeatedly | 1 | minor | [creedengo GCI11](https://github.com/green-code-initiative/creedengo-rules-specifications), RWEB 0057 |
| Polling continues while the tab is hidden | 1 | minor | RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |
| Statements re-prepared per request, unlike auth.js | 1 | minor | RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) |

<details open><summary><b>Findings</b></summary>

#### [major] Post-booking reload served stale from cache: [`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52)

- **Code**: `chargerCreneaux();`
- **Finding**: After a successful POST, reserver() calls chargerCreneaux(), which fetches the same URL (/api/creneaux?tri=...). src/routes/creneaux.js:16 marks that response 'Cache-Control: public, max-age=60', so the browser usually reuses its cached copy. Within that minute the extra request is wasted and the remaining-places count is wrong. Because the cache is public, shared caches can also keep serving the old counts. The user may then refresh or retry, which creates more traffic. (found by the whole-repo pass)
- **Fix**: Option 1: after a 201, update the slot's places_restantes in the DOM directly instead of reloading the list. Option 2: send the booking response with the updated slot. Either way, change the list endpoint to 'private, no-cache' with an ETag based on the data, so the browser revalidates it cheaply (a small 304 reply) instead of reusing stale data.
- **References**: RWEB 0072, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id dc6c184821`

  Suggested patch (model finding, no rule to run again; review it), [patches/dc6c184821.diff](patches/dc6c184821.diff):

  ```diff
  @@ -50,5 +50,12 @@
     document.getElementById("texte-affluence").textContent =
       reponse.ok ? "Créneau réservé." : "Ce créneau n'est plus disponible.";
  -  chargerCreneaux();
  +  const actif = reponse.ok && document.activeElement ? document.activeElement.closest("li.creneau") : null;
  +  const texte = actif ? actif.querySelector("span") : null;
  +  const places = texte ? texte.textContent.match(/(\d+) places $/) : null;
  +  if (places) {
  +    texte.textContent = texte.textContent.replace(/\d+ places $/, Math.max(0, Number(places[1]) - 1) + " places ");
  +  } else {
  +    chargerCreneaux();
  +  }
   }
   
  ```

  After a successful booking (201), the clicked slot's remaining-places count is now lowered by one directly on the page, so the list is not fetched again. The list still reloads if the booking fails or if the clicked slot can't be found on the page. The browser does not always focus a clicked button (Safari often doesn't), so that reload path matters. One change is needed outside these lines: in src/routes/creneaux.js line 16, replace 'Cache-Control: public, max-age=60' with 'private, no-cache'. That file should also send an ETag built from the JSON data and reply 304 when If-None-Match matches (Express does this with its default etag setting and res.json). This server change makes the reload path fetch fresh counts, and other caches will no longer keep serving old counts.

#### [minor] Below-the-fold map image loaded eagerly: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: The access map sits in the last section of the page, well below the fold, but it has no loading="lazy". It is downloaded on every visit, even by visitors who only check the opening hours or the crowd level and never scroll down to it.
- **Fix**: Add loading="lazy" and decoding="async" to the image, e.g. `<img src="img/plan.svg" width="480" height="300" loading="lazy" decoding="async" alt="Plan d'accès">`, and make sure the SVG is minified.
- **References**: RWEB 0046, [RGESN 6.5](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a605da364c`

#### [minor] Date formatter rebuilt on every call: [`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4)

- **Code**: `return new Intl.DateTimeFormat("fr-FR", { weekday: "long", hour: "2-digit", minute: "2-digit" }).format(new Date(iso));`
- **Finding**: Each call to formaterHeure creates a new Intl.DateTimeFormat object, and creating one is costly. The loop in chargerCreneaux calls it twice for every slot (lines 28 and 32), so every list render builds 2×N identical formatters and formats the same date twice.
- **Fix**: Create the formatter once at module level (const FORMAT_HEURE = new Intl.DateTimeFormat(...)) and use FORMAT_HEURE.format(...). In the loop, compute formaterHeure(c.debut) once per item, store it in a variable, and use that variable for both the text and the aria-label.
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
- **Finding**: chargerAffluence sends a network request every minute for as long as the page is open, even when the tab is in the background and nobody can see the result. This causes server requests and network wake-ups that serve no purpose.
- **Fix**: Use the Page Visibility API: stop the interval (or skip the fetch) when document.hidden is true, and refresh once on 'visibilitychange' when the tab becomes visible again. If you can, use conditional requests (ETag / 304) or server-sent events instead.
- **References**: RWEB 0021, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 52ad7af8bf`

#### [minor] Statements re-prepared per request, unlike auth.js: [`src/routes/creneaux.js:21`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L21)

- **Code**: `const { presents, capacite } = db.prepare("SELECT presents, capacite FROM affluence WHERE id = 1").get();`
- **Finding**: src/routes/auth.js:9 prepares its statement once when the module loads. creneaux.js instead calls db.prepare() inside every handler: here (on the endpoint each client polls every minute, see app.js:58), at lines 12-14 for the list, and at lines 27 and 30 inside the booking transaction. SQLite then parses and plans the same SQL on every call. (found by the whole-repo pass)
- **Fix**: Follow the auth.js pattern: prepare the affluence SELECT, the UPDATE and the INSERT once at module level. For the list, prepare one statement for each allowed sort column (there are only three in TRI) and reuse it.
- **References**: RWEB 0016, [RGESN 6.2](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id e1ae65d402`

</details>

## 5. To be confirmed by a person (3)

Findings a person should check: model findings the second opinion could not settle, topics set aside by configuration, and rule findings that the code alone cannot decide (for example a call to a route the server does not seem to declare).

- [major] Security, [`public/js/app.js:42`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L42): Call to a route or page that does not exist. The code sends the user to connexion.html, and no such page exists in the repository. The feature is broken for every user; check whether the route is built in a way Prisme does not follow.
- [major] Security, [`public/mentions.html:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L13): Promised data deletion not implemented. The legal notice promises that email addresses are deleted after one year of inactivity. The nageurs schema has no last-activity column, and no script or route ever deletes accounts. Also, src/middleware/authentification.js accepts 30-day tokens with
- [major] Security, [`src/routes/auth.js:8`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/auth.js#L8): Rate limiter keyed on reverse proxy IP. server.js listens only on 127.0.0.1 (so it must run behind a reverse proxy) but never sets app.set('trust proxy'). express-rate-limit then sees the proxy's address as req.ip for every client. The 10-attempt limit on /connexion is shared by all users:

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
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done |  | model |
| Security | Secrets in the code and the git history | done | 1 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done |  | rules, semgrep, model |
| Security | Access control and authentication | done | 1 | model |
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

This audit used about **7.81 Wh** and **0.68 g CO2e**, the same as a 10 W LED bulb for 46.9 minutes. **11 of 18 findings (61%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 237 s | measured |
| Model calls | 17 | measured; 35 served from the cache |
| Tokens sent / generated | 56,409 / 17,895 | reported by the backend |
| Tokens saved by the cache | 114,233 | calls already made in a previous audit |
| GPU energy (NVIDIA GeForce RTX 3060 Laptop GPU) | 1.43 Wh | **measured** (nvidia-smi, 143 samples, 21.8 W average) |
| Rest of the machine | 2.30 Wh | estimated: 35 W x duration |
| Model server side | 4.08 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $0.74 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 434 mWh | total / findings kept |
| Carbon | 0.68 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 4 finding(s); gitleaks: 0 finding(s); osv-scanner: 7 finding(s); semgrep: 0 finding(s); html-validate: 2 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 17 calls, 35 cached answers, 0 failures, 207.3 s of compute. Every prompt and answer is logged in `runs/audit-05-piscine/20261204-154100/prompts.jsonl`.

**Findings rejected by the verifier**: 2 (1 x duplicate, 1 x second opinion). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

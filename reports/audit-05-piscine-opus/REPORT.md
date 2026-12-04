# Audit report: audit-05-piscine-opus

Generated on 2026-12-04 13:47 by Prisme (backend: **claude:opus**), commit `27b258a`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 2 | 2 | 4 | **A** (very good) |
| Security | 2 | 6 | 4 | 12 | **D** (poor) |
| Green IT | 0 | 1 | 5 | 6 | **A** (very good) |
| **Total** | **2** | **9** | **11** | **22** | |

**Project overview** (explorer agent): Piscine des Tilleuls is a small Node.js (>=20, CommonJS) web app for a public swimming pool. It shows opening hours and how busy the pool is right now, and lets signed-in swimmers book time slots. The Express server (src/server.js) adds helmet, compression, a 100kb JSON body limit and a hand-written CORS allowlist read from ORIGINES_AUTORISEES. It serves the static French front end in public/ (index.html, mentions.html, js/app.js, css/style.css, SVG images) with a 7-day cache, and mounts the API routers under /api (auth router at a partly hidden path, plus /api/creneaux). Data lives in SQLite through better-sqlite3 (src/db.js, seeded by scripts/initialiser.js). Authentication uses bcrypt password hashes, a JWT (jsonwebtoken is the likely package, though its name is masked in package.json) checked by src/middleware/authentification.js, and express-rate-limit. Bookings use a database transaction that lowers places_restantes and inserts a row into reservations.

**Patches**: 8 written as diffs in `patches/`; 1 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 7 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 1 proven patch(es); `patches/all.diff` holds 5 patch(es), proven or to review, that parse and passed the checks; 3 left out because they change the same lines as another one.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): web application with server code; 4 server routes; authentication in the code. No severity adjusted; secrets are never adjusted.

### Top 10

1. **[critical] Secret or API key committed** (Security): [`.env.example:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/.env.example#L4). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
2. **[critical] Vulnerable dependency: tar 6.2.1** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1). Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
3. **[major] Insufficient text contrast** (Accessibility): [`public/css/style.css:16`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/css/style.css#L16). Reach a ratio of at least 4.5:1 (3:1 for large text).
4. **[major] Image without a text alternative** (Accessibility): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
5. **[major] Vulnerable dependency: body-parser 1.20.3** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1) (+5 more like this). Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
6. **[major] Demo account with fixed credentials always created** (Security): [`scripts/initialiser.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/scripts/initialiser.js#L13). Only create the demo account in development, for example when NODE_ENV !== 'production'.
7. **[major] Secret or API key committed** (Security): [`tests/creneaux.test.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/tests/creneaux.test.js#L4). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
8. **[major] SQL statements re-prepared on every request** (Green IT): [`src/routes/creneaux.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L13). Prepare the statements once at module level, as auth.js does. For the sort column, prepare one statement per entry in TRI (three in total) and pick the right one at request time.
9. **[minor] Accessibility issue reported by html-validate** (Accessibility): [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53). Fix the markup according to the html-validate rule.
10. **[minor] Legal page lacks shared header, navigation and footer** (Accessibility): [`public/mentions.html:10`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L10). Reuse the same skip link, `<header class="entete">` (logo and `<nav aria-label="Navigation principale">` with links pointing to index.html#horaires, etc.) and `<footer class="pied">` in mentions.html, ideally from a shared...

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

**Footprint of this audit**: 23.92 Wh, 2.05 g CO2e, 50 model call(s); 15 of 22 findings found without the model. Details at the end of the report.

## 2. Accessibility (4 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Insufficient text contrast | 1 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Image without a text alternative | 1 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| Accessibility issue reported by html-validate | 1 | minor | RGAA 8.2 |
| Legal page lacks shared header, navigation and footer | 1 | minor |  |

<details open><summary><b>Findings</b></summary>

#### [major] Insufficient text contrast: [`public/css/style.css:16`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/css/style.css#L16)

- **Code**: `color: var(--bleu);`
- **Finding**: "a": text rgb(11, 79, 124) on rgb(11, 79, 124) (background of header.entete), ratio 1.00:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 0d7dc3fcfa`

  Suggested patch (the rule still fires on the patched copy), [patches/0d7dc3fcfa.diff](patches/0d7dc3fcfa.diff):

  ```diff
  @@ -15,4 +15,8 @@
   a {
     color: var(--bleu);
  +}
  +
  +header.entete a {
  +  color: #fff;
   }
   
  ```

  The default link colour (var(--bleu), rgb(11, 79, 124)) is the same as the background of header.entete, so links in the header have a contrast ratio of 1:1. I kept the global link colour and added a rule that makes links inside header.entete white (#fff). White on rgb(11, 79, 124) gives a ratio of about 8.7:1, which passes the 4.5:1 minimum. The links still get the yellow focus outline from the :focus-visible rule. No changes are needed outside these lines.

#### [major] Image without a text alternative: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: Image "img/plan.svg" has no alt attribute.
- **Fix**: Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
- **References**: RGAA 1.1, WCAG 1.1.1 (A)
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
- **References**: RGAA 8.2
- **Severity**: minor | **Source**: html-validate | **Confidence**: high | `id 722ec95194`

#### [minor] Legal page lacks shared header, navigation and footer: [`public/mentions.html:10`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L10)

- **Code**: `<main id="contenu">`
- **Finding**: index.html has a skip link, a header with the logo, a labelled main navigation (`<nav aria-label="Navigation principale">`) and a footer. mentions.html, which uses the same stylesheet, has none of them. Its only way out is the 'Retour à l'accueil' link. Screen reader users who jump to the navigation or banner landmarks find nothing, and the page's structure and wayfinding differ from the rest of the site (WCAG 3.2.3 Consistent Navigation, 3.2.4 Consistent Identification, 2.4.5 Multiple Ways). (found by the whole-repo pass)
- **Fix**: Reuse the same skip link, `<header class="entete">` (logo and `<nav aria-label="Navigation principale">` with links pointing to index.html#horaires, etc.) and `<footer class="pied">` in mentions.html, ideally from a shared include or template so the pages can't drift apart.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 42d040b94c`

</details>

## 3. Security (12 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 7 | critical | OWASP A03:2025 Software Supply Chain Failures; tar: GHSA-23hp-3jrh-7fpw GHSA-34x7-hfp2-rc4v; body-parser: GHSA-27r3-jxmh-p828 GHSA-v422-hmwv-36x6; path-to-regexp: GHSA-37ch-88jc-xwx2; qs: GHSA-4mjr-xmp4-gh2g GHSA-6pq8-jhm2-2vcw; compression: GHSA-vc2v-76pw-4v95; ... (each finding below) |
| Secret or API key committed | 2 | critical | CWE-798 |
| Demo account with fixed credentials always created | 1 | major | CWE-798 |
| No dependency lock file | 1 | minor | OWASP A03:2025 Software Supply Chain Failures |
| Past slots bookable despite list filter | 1 | minor |  |

<details open><summary><b>Findings</b></summary>

#### [critical] Secret or API key committed: [`.env.example:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/.env.example#L4)

- **Code**: `JWT_SECRET=remp************`
- **Finding**: gitleaks rule generic-api-key: Detected a Generic API Key, potentially exposing access to various services and sensitive operations..
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: gitleaks | **Confidence**: high | `id 5314a017b6`

#### [critical] Vulnerable dependency: tar 6.2.1: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `tar@6.2.1`
- **Finding**: tar 6.2.1: 22 known vulnerabilities, max CVSS 9.2 (GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-7c32-79xj-j3jp, GHSA-83g3-92jg-28cx, GHSA-8qq5-rm4j-mr97...). Version 8.0.2 fixes all of them. Transitive dependency, brought in by bcrypt. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-23hp-3jrh-7fpw, GHSA-34x7-hfp2-rc4v, GHSA-7c32-79xj-j3jp
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: critical | **Source**: osv-scanner | **Confidence**: high | `id f34d7c5895`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/f34d7c5895.diff](patches/f34d7c5895.diff):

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
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-27r3-jxmh-p828, GHSA-v422-hmwv-36x6
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id 0f2cb9b568`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/0f2cb9b568.diff](patches/0f2cb9b568.diff):

  **Before applying it**:

  - it changes the same lines as patch f34d7c5895 (Vulnerable dependency: tar 6.2.1): apply one of the two; the combined diffs keep f34d7c5895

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
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-37ch-88jc-xwx2
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id b6de2d603c`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/b6de2d603c.diff](patches/b6de2d603c.diff):

  **Before applying it**:

  - it changes the same lines as patch f34d7c5895 (Vulnerable dependency: tar 6.2.1): apply one of the two; the combined diffs keep f34d7c5895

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
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-4mjr-xmp4-gh2g, GHSA-6pq8-jhm2-2vcw, GHSA-6rw7-vpxm-498p
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id d0cc630fad`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/d0cc630fad.diff](patches/d0cc630fad.diff):

  **Before applying it**:

  - it changes the same lines as patch f34d7c5895 (Vulnerable dependency: tar 6.2.1): apply one of the two; the combined diffs keep f34d7c5895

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
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-vc2v-76pw-4v95
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id a65d34e3e1`

  Suggested patch (the rule cannot be re-run on this file alone), [patches/a65d34e3e1.diff](patches/a65d34e3e1.diff):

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
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 442d70fb64`

#### [major] Secret or API key committed: [`tests/creneaux.test.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/tests/creneaux.test.js#L4)

- **Code**: `const FIXTURE = { email: "nage************", motDePasse: "test***********" };`
- **Finding**: Test code (never deployed): severity lowered one level. Secret value assigned to "motDePasse" in plain text (value masked in this report).
- **Fix**: Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
- **References**: CWE-798
- **OWASP cheat sheet**: [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: rule | **Confidence**: high | `id 8484f3d71e`

#### [minor] No dependency lock file: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `{`
- **Finding**: package.json without a lock file.
- **Fix**: Commit package-lock.json, poetry.lock or pinned requirements for reproducible builds.
- **References**: OWASP A03:2025 Software Supply Chain Failures
- **OWASP cheat sheet**: [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id 14fb6ec7aa`

#### [minor] Vulnerable dependency: @eslint/plugin-kit 0.2.8: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `@eslint/plugin-kit@0.2.8`
- **Finding**: @eslint/plugin-kit 0.2.8: 1 known vulnerability, max CVSS 2.3 (GHSA-xffm-g5w8-qvg7). Version 0.3.4 fixes all of them. Transitive dependency, brought in by eslint. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade eslint to a version that uses @eslint/plugin-kit 0.3.4 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-xffm-g5w8-qvg7
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 52001506d2`

#### [minor] Vulnerable dependency: on-headers 1.0.2: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `on-headers@1.0.2`
- **Finding**: on-headers 1.0.2: 1 known vulnerability, max CVSS 3.4 (GHSA-76c9-3jph-rj3q). Version 1.1.0 fixes all of them. Transitive dependency, brought in by compression. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade compression to a version that uses on-headers 1.1.0 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-76c9-3jph-rj3q
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: minor | **Source**: osv-scanner | **Confidence**: high | `id 65c02f6ea8`

#### [minor] Past slots bookable despite list filter: [`src/routes/creneaux.js:27`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L27)

- **Code**: `const maj = db.prepare("UPDATE creneaux SET places_restantes = places_restantes - 1 WHERE id = ? AND places_restantes > 0")`
- **Finding**: The list endpoint only shows future slots (WHERE debut >= datetime('now')), but the booking query does not have this condition. A client that calls POST /api/creneaux/:id/reservation directly can book slots that are already over, which pollutes the bookings data. (found by the whole-repo pass)
- **Fix**: Add AND debut >= datetime('now') to the booking UPDATE so it matches the rule used by the list endpoint.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id d3a710245f`

</details>

## 4. Green IT (6 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| SQL statements re-prepared on every request | 1 | major | RWEB 0016, RGESN 6.2 |
| Below-the-fold map image loaded eagerly | 1 | minor | RWEB 0046, RGESN 6.5 |
| Date formatter rebuilt on every call | 1 | minor | RWEB 0016, RGESN 6.2 |
| Same DOM element looked up repeatedly | 1 | minor | creedengo GCI11, RWEB 0057 |
| Redirect to a login page that doesn't exist | 1 | minor |  |
| Static assets served without HTTP caching | 1 | minor | RWEB 0074, RGESN 6.2 |

<details open><summary><b>Findings</b></summary>

#### [major] SQL statements re-prepared on every request: [`src/routes/creneaux.js:13`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L13)

- **Code**: `.prepare('SELECT id, bassin, debut, fin, places_restantes FROM creneaux`
- **Finding**: src/routes/auth.js prepares its statement once when the module loads (line 9: const parEmail = db.prepare(...)). creneaux.js does not follow that pattern. It calls db.prepare inside the handlers: the slot list (line 13), the crowd count (line 21, which the page asks for every minute from every open tab) and both statements inside the booking transaction (lines 27 and 30). SQLite has to parse and plan the same SQL again on each call, which wastes CPU on every request. (found by the whole-repo pass)
- **Fix**: Prepare the statements once at module level, as auth.js does. For the sort column, prepare one statement per entry in TRI (three in total) and pick the right one at request time. Also hoist the affluence SELECT and the UPDATE/INSERT used in the transaction.
- **References**: RWEB 0016, RGESN 6.2
- **Severity**: major | **Source**: llm:opus | **Confidence**: high | `id 2451794bba`

  Suggested patch (model finding, no rule to run again; review it), [patches/2451794bba.diff](patches/2451794bba.diff):

  ```diff
  @@ -6,11 +6,15 @@
   const TRI = { date: "debut", bassin: "bassin", places: "places_restantes" };
   const PAR_PAGE = 20;
  +const listeParTri = {};
  +Object.keys(TRI).forEach(function (cle) {
  +  listeParTri[cle] = db.prepare(`SELECT id, bassin, debut, fin, places_restantes FROM creneaux
  +              WHERE debut >= datetime('now') ORDER BY ${TRI[cle]} LIMIT ? OFFSET ?`);
  +});
  +const parAffluence = db.prepare("SELECT presents, capacite FROM affluence WHERE id = 1");
   
   router.get("/", function (req, res) {
  -  const colonne = TRI[req.query.tri] || "debut";
  +  const tri = Object.prototype.hasOwnProperty.call(listeParTri, req.query.tri) ? req.query.tri : "date";
     const page = Math.max(0, parseInt(req.query.page, 10) || 0);
  -  const creneaux = db
  -    .prepare(`SELECT id, bassin, debut, fin, places_restantes FROM creneaux
  -              WHERE debut >= datetime('now') ORDER BY ${colonne} LIMIT ? OFFSET ?`)
  +  const creneaux = listeParTri[tri]
       .all(PAR_PAGE, page * PAR_PAGE);
     res.set("Cache-Control", "public, max-age=60");
  @@ -19,5 +23,5 @@
   
   router.get("/affluence", function (req, res) {
  -  const { presents, capacite } = db.prepare("SELECT presents, capacite FROM affluence WHERE id = 1").get();
  +  const { presents, capacite } = parAffluence.get();
     res.set("Cache-Control", "public, max-age=30");
     res.json({ presents, capacite });
  ```

  The slot list now uses three statements, one for each TRI key ("date", "bassin", "places"). They are prepared once when the module loads, and each request picks one by key. Any unknown "tri" value falls back to "date", which sorts by debut like before. The affluence SELECT is also prepared once at module level. Change needed outside these lines: move the two db.prepare calls inside the booking transaction (around lines 27 and 30, the UPDATE and the INSERT) to module-level constants. The transaction should then call .run() on those constants.

#### [minor] Below-the-fold map image loaded eagerly: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: The access map sits in the last section of the page, well below the fold, but it has no loading="lazy". It is downloaded on every visit, even by visitors who only check the opening hours or the crowd level and never scroll down to it.
- **Fix**: Add loading="lazy" and decoding="async" to the image, e.g. `<img src="img/plan.svg" width="480" height="300" loading="lazy" decoding="async" alt="Plan d'accès">`, and make sure the SVG is minified.
- **References**: RWEB 0046, RGESN 6.5
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a605da364c`

#### [minor] Date formatter rebuilt on every call: [`public/js/app.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L4)

- **Code**: `return new Intl.DateTimeFormat("fr-FR", { weekday: "long", hour: "2-digit", minute: "2-digit" }).format(new Date(iso));`
- **Finding**: Each call to formaterHeure creates a new Intl.DateTimeFormat object, and creating one is costly. The loop in chargerCreneaux calls it twice for every slot (lines 28 and 32), so every list render builds 2×N identical formatters and formats the same date twice.
- **Fix**: Create the formatter once at module level (const FORMAT_HEURE = new Intl.DateTimeFormat(...)) and use FORMAT_HEURE.format(...). In the loop, compute formaterHeure(c.debut) once per item, store it in a variable, and use that variable for both the text and the aria-label.
- **References**: RWEB 0016, RGESN 6.2
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id 80461b3a6e`

#### [minor] Same DOM element looked up repeatedly: [`public/js/app.js:11`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L11)

- **Code**: `document.getElementById("texte-affluence").textContent = presents + " nageurs sur " + capacite + " places";`
- **Finding**: "texte-affluence" is looked up 3 times in the DOM.
- **Fix**: Keep the element in a variable instead of querying it every time.
- **References**: creedengo GCI11, RWEB 0057
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id cd5fe742fb`

#### [minor] Redirect to a login page that doesn't exist: [`public/js/app.js:42`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L42)

- **Code**: `window.location.href = "connexion.html?retour=" + encodeURIComponent("#creneaux");`
- **Finding**: Visitors who aren't logged in are sent to connexion.html, but public/ has no such file: it holds only index.html and mentions.html, and server.js serves only that folder. Each booking attempt without a login triggers a page load that ends in a 404. The user then has to go back and reload index.html with its CSS and JS, so the round trips are wasted and the booking can never be completed. (found by the whole-repo pass)
- **Fix**: Add a connexion.html page (or a login form inside index.html) that posts to /api/auth/connexion, or log the user in inline without leaving the page.
- **Severity**: minor | **Source**: llm:opus | **Confidence**: high | `id a10a0aca5e`

#### [minor] Static assets served without HTTP caching: [`src/server.js:29`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/server.js#L29)

- **Code**: `app.use(express.static(path.join(__dirname, "../public"), { maxAge: "7d" }));`
- **Finding**: express.static without maxAge: no browser caching.
- **Fix**: Set Cache-Control / maxAge on static assets.
- **References**: RWEB 0074, RGESN 6.2
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ef93ef2859`

</details>

## 5. To be confirmed by a person (2)

Model findings that look plausible but where the reviewer lacked context.

- [major] Green IT, [`public/js/app.js:58`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L58): Polling a value nothing ever updates. The client asks /api/creneaux/affluence for the crowd count every minute, forever, even when the tab is in the background. But nothing in the project ever changes that value: scripts/initialiser.js inserts the row once with presents = 0 (line 9), and
- [minor] Green IT, [`public/js/app.js:52`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L52): Full list re-downloaded after each booking. After a booking, the client fetches the whole list of up to 20 slots again only to update one counter. The POST route in creneaux.js returns just {ok:true} (line 38), so the client has no other way to learn the new count. Also, the GET route sets Cac

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 1 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done | 1 | rules, model |
| Accessibility | Tables (RGAA 5) | done |  | rules, model |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done |  | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done |  | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | not applicable |  | no iframe |
| Accessibility | Forms (RGAA 11) | done |  | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 1 | model |
| Security | Secrets in the code and the git history | done | 3 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done |  | rules, semgrep, model |
| Security | Access control and authentication | done | 1 | model |
| Security | Vulnerable or unpinned dependencies | done | 8 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | not applicable |  | no script or stylesheet loaded from another domain |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done |  | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Green IT | Images: weight, format, size | done |  | rules, model |
| Green IT | Lazy loading and autoplay | done |  | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done |  | rules, eslint, model |
| Green IT | Compression and browser caching | done | 1 | rules, model |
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

This audit used about **23.92 Wh** and **2.05 g CO2e**, the same as a 10 W LED bulb for 143.5 minutes. **15 of 22 findings (68%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 477 s | measured |
| Model calls | 50 | measured; 0 served from the cache |
| Tokens sent / generated | 149,371 / 30,725 | reported by the backend |
| GPU energy (NVIDIA GeForce RTX 3060 Laptop GPU) | 7.28 Wh | **measured** (nvidia-smi, 420 samples, 55.1 W average) |
| Rest of the machine | 4.63 Wh | estimated: 35 W x duration |
| Model server side | 12.00 Wh | estimated: 0.24 Wh per call (median Gemini Apps prompt, Google, Aug 2025 (no figure published for Claude)) |
| Equivalent API price | $1.54 | reported by Claude Code (covered here by the subscription) |
| Energy per finding | 1.09 Wh | total / findings kept |
| Carbon | 2.05 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix); 0.03 g per remote call |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 6 finding(s); gitleaks: 2 finding(s); osv-scanner: 7 finding(s); semgrep: 0 finding(s); html-validate: 2 finding(s); eslint: 0 finding(s)

**Model agents**: backend `claude:opus`, 50 calls, 0 cached answers, 0 failures, 412.1 s of compute. Every prompt and answer is logged in `runs/audit-05-piscine-opus/20261204-134755/prompts.jsonl`.

**Findings rejected by the verifier**: 2 (2 x topic excluded by configuration). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

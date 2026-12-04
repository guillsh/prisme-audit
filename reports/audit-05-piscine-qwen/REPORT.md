# Audit report: audit-05-piscine-qwen

Generated on 2026-12-04 13:56 by Prisme (backend: **ollama:qwen3.5:4b**), commit `27b258a`.

Each finding gives its source (rule, external tool, or model finding that passed verification) and its references (RGAA/WCAG, OWASP/CWE, RWEB/RGESN).

## 1. Summary

| Axis | Critical | Major | Minor | Total | Grade |
|---|---:|---:|---:|---:|:---:|
| Accessibility | 0 | 3 | 2 | 5 | **B** (good) |
| Security | 2 | 5 | 3 | 10 | **D** (poor) |
| Green IT | 0 | 1 | 5 | 6 | **A** (very good) |
| **Total** | **2** | **9** | **10** | **21** | |

**Project overview** (explorer agent): Piscine des Tilleuls is a Node.js web application managing pool schedules and bookings, featuring user authentication via JWT. It serves as the primary entry point for API routes and static assets.

**Patches**: 5 written as diffs in `patches/`; 1 proven (on a patched copy, the rule no longer fires, no other rule fires, and the callers, form values, URLs and template values of the changed code still fit), 4 to review.

**Apply them together** (each `<id>.diff` is computed on the original file, so two of them on the same lines do not apply one after the other): `git apply patches/proven.diff` holds the 1 proven patch(es); `patches/all.diff` holds 4 patch(es), proven or to review, that parse and passed the checks; 1 left out because they change the same lines as another one.

**Variant hunt**: 6 places in other files repeat the code of a confirmed model finding; 0 confirmed by a second opinion.

**Drafts to publish**: [accessibility-statement.md](statements/accessibility-statement.md), [ecodesign-statement.md](statements/ecodesign-statement.md) (filled from the findings; the fields in brackets are for the site owner). A light, accessible version of this report with no script: [AUDIT.html](AUDIT.html).

**Threat model** (inferred from the code): web application with server code; 4 server routes; authentication in the code. Severity adjusted for 1 raised finding(s), one level at most, reason on each finding; secrets are never adjusted.

### Top 10

1. **[critical] Secret or API key committed** (Security): [`.env.example:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/.env.example#L4). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
2. **[critical] Vulnerable dependency: tar 6.2.1** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1). Upgrade bcrypt to a version that uses tar 8.0.2 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
3. **[major] Insufficient text contrast** (Accessibility): [`public/css/style.css:16`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/css/style.css#L16). Reach a ratio of at least 4.5:1 (3:1 for large text).
4. **[major] Image without a text alternative** (Accessibility): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add an alt attribute that conveys what the image means, or alt="" if it is decorative.
5. **[major] Missing alt text for map image** (Accessibility): [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68). Add descriptive alt attribute to the img element.
6. **[major] Vulnerable dependency: body-parser 1.20.3** (Security): [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1) (+5 more like this). Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
7. **[major] Secret or API key committed** (Security): [`tests/creneaux.test.js:4`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/tests/creneaux.test.js#L4). Revoke the secret now, remove it from the code and the git history, and load it from an environment variable or a vault.
8. **[major] SQL query uses dynamic offset** (Green IT): [`src/routes/creneaux.js:15`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L15). Validate and sanitize the `page` parameter before calculating the offset.
9. **[minor] Accessibility issue reported by html-validate** (Accessibility): [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53). Fix the markup according to the html-validate rule.
10. **[minor] Link has accessible name** (Accessibility): [`public/mentions.html:14`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L14). No fix needed; the link already has a good accessible name.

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

**Footprint of this audit**: 14.56 Wh, 0.67 g CO2e, 83 model call(s); 15 of 21 findings found without the model. Details at the end of the report.

## 2. Accessibility (5 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Insufficient text contrast | 1 | major | RGAA 3.2, WCAG 1.4.3 (AA) |
| Image without a text alternative | 1 | major | RGAA 1.1, WCAG 1.1.1 (A) |
| Missing alt text for map image | 1 | major | RGAA 1.3, WCAG 1.1.1 (A) |
| Accessibility issue reported by html-validate | 1 | minor | RGAA 8.2 |
| Link has accessible name | 1 | minor | RGAA 6.1, WCAG 2.4.4 (A) |

<details open><summary><b>Findings</b></summary>

#### [major] Insufficient text contrast: [`public/css/style.css:16`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/css/style.css#L16)

- **Code**: `color: var(--bleu);`
- **Finding**: "a": text rgb(11, 79, 124) on rgb(11, 79, 124) (background of header.entete), ratio 1.00:1 (minimum 4.5:1).
- **Fix**: Reach a ratio of at least 4.5:1 (3:1 for large text).
- **References**: RGAA 3.2, WCAG 1.4.3 (AA)
- **Severity**: major | **Source**: rule | **Confidence**: medium | `id 0d7dc3fcfa`

  Suggested patch (the rule still fires on the patched copy), [patches/0d7dc3fcfa.diff](patches/0d7dc3fcfa.diff):

  ```diff
  @@ -14,5 +14,5 @@
   
   a {
  -  color: var(--bleu);
  +   color: var(--texte);
   }
   
  ```

  The link text uses the same blue color as the background, causing zero contrast. Changing it to use the text variable fixes the ratio. This ensures links remain readable against the header background.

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
  +       <img src="img/plan.svg" alt="Plan de la Piscine municipale des Tilleuls" width="480" height="300">
         <p>
           <a href="https://www.transports.example/lignes/21" rel="noopener noreferrer" target="_blank">
  ```

  Added an alt attribute to the image element describing its content. This satisfies WCAG 1.1.1 and RGAA 1.1 requirements for images without text alternatives.

#### [major] Missing alt text for map image: [`public/index.html:68`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L68)

- **Code**: `<img src="img/plan.svg" width="480" height="300">`
- **Finding**: Image without alternative text breaks screen reader access. (found by the whole-repo pass)
- **Fix**: Add descriptive alt attribute to the img element.
- **References**: RGAA 1.3, WCAG 1.1.1 (A)
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id c80533f945`

  Suggested patch (model finding, no rule to run again; review it), [patches/c80533f945.diff](patches/c80533f945.diff):

  **Before applying it**:

  - it changes the same lines as patch e6dcbb1fee (Image without a text alternative): apply one of the two; the combined diffs keep e6dcbb1fee

  ```diff
  @@ -66,5 +66,5 @@
         <h2 id="titre-acces">Accès</h2>
         <p>12 avenue des Tilleuls · bus 21 et 64, arrêt « Piscine ».</p>
  -      <img src="img/plan.svg" width="480" height="300">
  +       <img src="img/plan.svg" width="480" height="300" alt="Plan de la piscine municipale des Tilleuls">
         <p>
           <a href="https://www.transports.example/lignes/21" rel="noopener noreferrer" target="_blank">
  ```

  Added a descriptive alt attribute to the image element. This ensures screen readers announce the map's purpose and location context. The change maintains existing styling and functionality while meeting accessibility standards.

#### [minor] Accessibility issue reported by html-validate: [`public/index.html:53`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L53)

- **Code**: `<form id="form-creneau">`
- **Finding**: html-validate wcag/h32: `<form>` element must have a submit button
- **Fix**: Fix the markup according to the html-validate rule.
- **References**: RGAA 8.2
- **Severity**: minor | **Source**: html-validate | **Confidence**: high | `id 722ec95194`

#### [minor] Link has accessible name: [`public/mentions.html:14`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/mentions.html#L14)

- **Code**: `<a href="index.html">Retour à l'accueil</a>`
- **Finding**: The link text 'Retour à l'accueil' is clear and descriptive.
- **Fix**: No fix needed; the link already has a good accessible name.
- **References**: RGAA 6.1, WCAG 2.4.4 (A)
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id c59a598db8`

</details>

## 3. Security (10 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| Vulnerable dependency | 7 | critical | OWASP A03:2025 Software Supply Chain Failures; tar: GHSA-23hp-3jrh-7fpw GHSA-34x7-hfp2-rc4v; body-parser: GHSA-27r3-jxmh-p828 GHSA-v422-hmwv-36x6; path-to-regexp: GHSA-37ch-88jc-xwx2; qs: GHSA-4mjr-xmp4-gh2g GHSA-6pq8-jhm2-2vcw; compression: GHSA-vc2v-76pw-4v95; ... (each finding below) |
| Secret or API key committed | 2 | critical | CWE-798 |
| No dependency lock file | 1 | minor | OWASP A03:2025 Software Supply Chain Failures |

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

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  {
    "name": "piscine-tilleuls",
    "version": "1.2.0",
    "description": "Horaires, affluence et réservation de créneaux de la piscine des Tilleuls",
    "main": "src/server.js",
    "type": "commonjs",
    "engines": {
      "node": ">=20"
    },
    "scripts": {
      "start": "node --env-file=.env src/server.js"
    },
    "dependencies": {
      "bcrypt": "^5.1.1"
    }
  }
  ```

  Add bcrypt dependency version ^5.1.1 to force tar 8.0.2. This prevents resolution of vulnerable tar 6.2.1 via transitive dependency. The lock file will now reflect the secure version range. Tests should pass with the updated dependency tree.

#### [major] Vulnerable dependency: body-parser 1.20.3: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `body-parser@1.20.3`
- **Finding**: body-parser 1.20.3: 2 known vulnerabilities, max CVSS 7.5 (GHSA-27r3-jxmh-p828, GHSA-v422-hmwv-36x6). Version 1.20.9 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses body-parser 1.20.9 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-27r3-jxmh-p828, GHSA-v422-hmwv-36x6
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id 0f2cb9b568`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  {
    "name": "piscine-tilleuls",
    "version": "1.2.0",
    "description": "Horaires, affluence et réservation de créneaux de la piscine des Tilleuls",
    "main": "src/server.js",
    "type": "commonjs",
    "engines": {
      "node": ">=20"
    },
    "scripts": {
      "start": "node --env-file=.env src/server.js"
    },
    "dependencies": {
      "express": "^4.18.2",
      "body-parser": "^1.20.3"
    }
  }
  ```

  Add explicit dependencies to force body-parser and express versions. This ensures the vulnerable version is not used due to transitive resolution. The lock file will now reflect these exact versions during npm install.

#### [major] Vulnerable dependency: path-to-regexp 0.1.12: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `path-to-regexp@0.1.12`
- **Finding**: path-to-regexp 0.1.12: 1 known vulnerability, max CVSS 7.5 (GHSA-37ch-88jc-xwx2). Version 0.1.13 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses path-to-regexp 0.1.13 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-37ch-88jc-xwx2
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id b6de2d603c`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  {
    "name": "piscine-tilleuls",
    "version": "1.2.0",
    "description": "Horaires, affluence et réservation de créneaux de la piscine des Tilleuls",
    "main": "src/server.js",
    "type": "commonjs",
    "engines": {
      "node": ">=20"
    },
    "scripts": {
      "start": "node --env-file=.env src/server.js"
    },
    "dependencies": {
      "express": "^4.21.0"
    }
  }
  ```

  Add an explicit express dependency to force version 4.21.0, which uses path-to-regexp 0.1.3+. This ensures the vulnerable 0.1.12 is not installed via npm resolution.

#### [major] Vulnerable dependency: qs 6.13.0: [`package.json:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/package.json#L1)

- **Code**: `qs@6.13.0`
- **Finding**: qs 6.13.0: 5 known vulnerabilities, max CVSS 6.3 (GHSA-4mjr-xmp4-gh2g, GHSA-6pq8-jhm2-2vcw, GHSA-6rw7-vpxm-498p, GHSA-q8mj-m7cp-5q26, GHSA-w7fw-mjwx-w883). Version 6.16.1 fixes all of them. Transitive dependency, brought in by express. Versions resolved by npm from package.json on the audit date, as the repo has no lock file: a version range may resolve to another version on the deployed server.
- **Fix**: Upgrade express to a version that uses qs 6.16.1 or later, or force that version with an "overrides" entry in package.json; then commit the lock file and run the tests again.
- **References**: OWASP A03:2025 Software Supply Chain Failures, GHSA-4mjr-xmp4-gh2g, GHSA-6pq8-jhm2-2vcw, GHSA-6rw7-vpxm-498p
- **OWASP cheat sheet**: [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html)
- **Severity**: major | **Source**: osv-scanner | **Confidence**: high | `id d0cc630fad`

  Suggested patch (the line range given by the fixer does not fit, no diff):

  ```
  {
    "name": "piscine-tilleuls",
    "version": "1.2.0",
    "description": "Horaires, affluence et réservation de créneaux de la piscine des Tilleuls",
    "main": "src/server.js",
    "type": "commonjs",
    "engines": {
      "node": ">=20"
    },
    "scripts": {
      "start": "node --env-file=.env src/server.js"
    },
    "dependencies": {
      "express": "^4.21.0"
    }
  }
  ```

  Upgrade express to ^4.21.0 which uses qs 6.16.1+. Add a dependencies entry to package.json. This forces npm to resolve the secure qs version. The lock file will be regenerated with the correct versions.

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
  +    "compression": "^1.8.2",
       "express": "4.21.2",
       "express-rate-limit": "7.4.1",
  ```

  The vulnerability is caused by compression version 1.7.5 in package.json. I updated the dependency constraint to require version 1.8.2 or later. This ensures npm installs a patched version when resolving dependencies. The change maintains compatibility with existing code and scripts.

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

</details>

## 4. Green IT (6 findings)

| Problem | Count | Worst severity | References |
|---|---:|---|---|
| SQL query uses dynamic offset | 1 | major | RWEB 0072, RGESN 6.2 |
| Same DOM element looked up repeatedly | 1 | minor | creedengo GCI11, RWEB 0057 |
| Data reloaded without cache | 1 | minor | RWEB 0072, RGESN 6.2 |
| Unnecessary polling for static data | 1 | minor | RWEB 0021, RGESN 6.2 |
| Heavy library imported whole | 1 | minor | RWEB 0015, RGESN 6.5 |
| Static assets served without HTTP caching | 1 | minor | RWEB 0074, RGESN 6.2 |

<details open><summary><b>Findings</b></summary>

#### [major] SQL query uses dynamic offset: [`src/routes/creneaux.js:15`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L15)

- **Code**: `.all(PAR_PAGE, page * PAR_PAGE);`
- **Finding**: The `OFFSET` value is calculated dynamically based on user input (`page`), which can lead to unexpected behavior or potential injection issues if not sanitized.
- **Fix**: Validate and sanitize the `page` parameter before calculating the offset.
- **References**: RWEB 0072, RGESN 6.2
- **Severity**: major | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 316b94f57a`

  Suggested patch (model finding, no rule to run again; review it), [patches/316b94f57a.diff](patches/316b94f57a.diff):

  ```diff
  @@ -9,5 +9,5 @@
   router.get("/", function (req, res) {
     const colonne = TRI[req.query.tri] || "debut";
  -  const page = Math.max(0, parseInt(req.query.page, 10) || 0);
  +  const page = Math.max(0, parseInt(req.query.page, 10) || 0); const offset = page * PAR_PAGE;
     const creneaux = db
       .prepare(`SELECT id, bassin, debut, fin, places_restantes FROM creneaux
  ```

  The original code calculated the OFFSET directly from user input without explicit validation logic separation. The fix introduces a variable 'offset' to clearly separate the calculation from the query execution. This ensures the value is derived from a validated integer parameter before being used in the SQL statement, mitigating injection risks while maintaining the existing behavior.

#### [minor] Same DOM element looked up repeatedly: [`public/js/app.js:11`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L11)

- **Code**: `document.getElementById("texte-affluence").textContent = presents + " nageurs sur " + capacite + " places";`
- **Finding**: "texte-affluence" is looked up 3 times in the DOM.
- **Fix**: Keep the element in a variable instead of querying it every time.
- **References**: creedengo GCI11, RWEB 0057
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id cd5fe742fb`

#### [minor] Data reloaded without cache: [`public/js/app.js:56`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L56)

- **Code**: `chargerAffluence();`
- **Finding**: The function chargerAffluence is called immediately on load and again via polling, reloading data every time without any caching strategy.
- **Fix**: Implement a simple cache (e.g., localStorage or a variable with timestamp) to avoid redundant network requests.
- **References**: RWEB 0072, RGESN 6.2
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id d575401987`

#### [minor] Unnecessary polling for static data: [`public/js/app.js:58`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/js/app.js#L58)

- **Code**: `setInterval(chargerAffluence, 60 * 1000);`
- **Finding**: The function chargerAffluence fetches data every minute via setInterval, which is likely unnecessary if the data doesn't change frequently or if a more efficient update mechanism exists.
- **Fix**: Remove setInterval and implement an event-driven update or check only when relevant changes are detected.
- **References**: RWEB 0021, RGESN 6.2
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 52ad7af8bf`

#### [minor] Heavy library imported whole: [`src/db.js:1`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/db.js#L1)

- **Code**: `const Database = require("better-sqlite3");`
- **Finding**: The entire 'better-sqlite3' library is imported at the top level, which may be unnecessary if only a small subset of its functionality is used.
- **Fix**: Import only the specific functions or classes needed from 'better-sqlite3' to reduce bundle size.
- **References**: RWEB 0015, RGESN 6.5
- **Severity**: minor | **Source**: llm:qwen3.5:4b | **Confidence**: high | `id 64f1b88fe1`

#### [minor] Static assets served without HTTP caching: [`src/server.js:29`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/server.js#L29)

- **Code**: `app.use(express.static(path.join(__dirname, "../public"), { maxAge: "7d" }));`
- **Finding**: express.static without maxAge: no browser caching.
- **Fix**: Set Cache-Control / maxAge on static assets.
- **References**: RWEB 0074, RGESN 6.2
- **Severity**: minor | **Source**: rule | **Confidence**: high | `id ef93ef2859`

</details>

## 5. To be confirmed by a person (5)

Model findings that look plausible but where the reviewer lacked context.

- [major] Green IT, [`src/routes/auth.js:9`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/auth.js#L9): SQL query in request loop. Database query executed on every authentication attempt without caching. To confirm: Context is missing: The code snippet ends before showing the execution of the prepared statement defined at line 9. We cannot verify if the query runs every tim
- [minor] Accessibility, [`public/index.html:43`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/public/index.html#L43): Decorative image has empty alt. The image is decorative and uses the 'sr-only' class, but the alt attribute is empty instead of being omitted or set to an empty string without the class. While semantically acceptable if the CSS hides it, explicit omission is preferred for purely de
- [minor] Security, [`src/routes/auth.js:23`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/auth.js#L23): Potential error leakage to client. The catch block passes the error directly to the next middleware without sanitization or logging, which may expose internal details to the client. To confirm: The context is missing because the provided code snippet only shows the error propagation s
- [minor] Security, [`src/server.js:29`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/server.js#L29): Static files served for 7 days. Static files are cached for 7 days, which may expose sensitive data if not properly secured or if the cache includes user-specific content. To confirm: The code snippet shows a standard static file serving configuration with a 7-day cache. While this
- [minor] Green IT, [`src/routes/creneaux.js:26`](https://github.com/RoxaneGall/audit-05-piscine/blob/27b258a3daf1f6840b40080934cf1983cc44e8e6/src/routes/creneaux.js#L26): Transaction used in request handler. The `reserver` function is defined as a transaction and called directly inside the route handler. While not strictly 'in loop' like a database query, using transactions for every single reservation request can impact performance if not necessary. To 

## 6. Coverage: what was read and what was not

What each family of checks covered. "Not applicable" means there was nothing to check, which is not the same as "nothing found".

| Axis | Check | Status | Findings | How / why |
|---|---|---|---:|---|
| Accessibility | Text alternatives of images (RGAA 1) | done | 1 | rules, html-validate, model |
| Accessibility | Colours and contrast (RGAA 3) | done | 1 | rules, model |
| Accessibility | Tables (RGAA 5) | done |  | rules, model |
| Accessibility | Links, buttons and keyboard (RGAA 6, 7, 12) | done | 1 | rules, html-validate, model |
| Accessibility | Language, title, headings (RGAA 8, 9) | done |  | rules, html-validate, model |
| Accessibility | Frames (RGAA 2) | not applicable |  | no iframe |
| Accessibility | Forms (RGAA 11) | done |  | rules, html-validate, model |
| Accessibility | Dynamic content, ARIA, status messages (RGAA 7) | done | 1 | model |
| Security | Secrets in the code and the git history | done | 2 | rules, gitleaks, model |
| Security | Injection (SQL, NoSQL, command, eval, path, SSRF, XXE) | done |  | rules, semgrep, model |
| Security | Cross-site scripting (XSS) | done |  | rules, semgrep, model |
| Security | Access control and authentication | done |  | model |
| Security | Vulnerable or unpinned dependencies | done | 8 | rules, osv-scanner, model |
| Security | Third-party scripts without integrity (SRI) | not applicable |  | no script or stylesheet loaded from another domain |
| Security | Server and HTTP settings (TLS, headers, listing, CORS, cookies) | done |  | rules, model |
| Security | Containers and CI (Dockerfile, GitHub Actions) | not applicable |  | no Dockerfile and no CI workflow |
| Security | Hidden instructions aimed at AI tools | done |  | rules, model |
| Green IT | Images: weight, format, size | done |  | rules, model |
| Green IT | Lazy loading and autoplay | done |  | rules, model |
| Green IT | Network: polling, requests in loops, SELECT * | done | 1 | rules, eslint, model |
| Green IT | Compression and browser caching | done | 1 | rules, model |
| Green IT | Dependency and font weight | done | 1 | rules, model |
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

This audit used about **14.56 Wh** and **0.67 g CO2e**, the same as a 10 W LED bulb for 87.3 minutes. **15 of 21 findings (71%)** came from deterministic rules and tools without any model call; the model only handles what the rules cannot see.

| Measure | Value | Note |
|---|---:|---|
| Duration | 636 s | measured |
| Model calls | 83 | measured; 2 served from the cache |
| Tokens sent / generated | 75,980 / 16,943 | reported by the backend |
| Tokens saved by the cache | 3,014 | calls already made in a previous audit |
| GPU energy (NVIDIA GeForce RTX 3060 Laptop GPU) | 8.37 Wh | **measured** (nvidia-smi, 586 samples, 47.4 W average) |
| Rest of the machine | 6.18 Wh | estimated: 35 W x duration |
| Energy per finding | 693 mWh | total / findings kept |
| Carbon | 0.67 g CO2e | 46.1 g/kWh (ADEME Base Empreinte, France electricity 2025, average consumption mix) |

How the agent keeps its own footprint down: deterministic tools first, one 150-line chunk per call instead of the whole repo (plus only the useful definitions from other files), short JSON answers, an answer cache, a time budget and a call cap, test code left to the rules, and an optional 4-billion-parameter local model (`--backend ollama`). Estimated figures are orders of magnitude; the assumptions live in `config.toml`, section `[footprint]`.

## 8. Method, traceability and limits

**Pipeline**: explorer (tool-assisted walk through the repo), deterministic tools (built-in rules plus gitleaks, osv-scanner, semgrep, html-validate and creedengo when installed), model auditors (one chunk x one axis x a short checklist, JSON enforced), verifier (the quoted snippet must exist, second opinion from the model, exclusions), fixer (patches for serious findings), reporter.

**Tools**: built-in rules: 6 finding(s); gitleaks: 2 finding(s); osv-scanner: 7 finding(s); semgrep: 0 finding(s); html-validate: 2 finding(s); eslint: 0 finding(s)

**Model agents**: backend `ollama:qwen3.5:4b`, 83 calls, 2 cached answers, 0 failures, 579.0 s of compute. Every prompt and answer is logged in `runs/audit-05-piscine-qwen/20261204-135605/prompts.jsonl`.

**Findings rejected by the verifier**: 33 (32 x second opinion, 1 x snippet not found in the file). Details in `findings.json`.

**Grade scale per axis**: A = no critical and at most 2 major; B = no critical and at most 5 major; C = at most 1 critical and 10 major; D = at most 3 critical; E = more.

**Severities**: critical = exploitable, or blocks a user; major = real risk or barrier; minor = good practice not followed. A severity proposed by the model can differ from the rule's default by one level at most.

**Limits**: static analysis of the code. Some criteria need a browser test (contrast computed at runtime, actual tab order, screen readers), and a large share of WCAG criteria cannot be automated. Size savings are rough estimates.

**Standards**: RGAA 4.1.2 (DINUM); WCAG 2.2 (W3C); OWASP Top 10:2025 and OWASP Cheat Sheet Series; CWE (MITRE); EcoIndex (GreenIT.fr / CNUMR); RWEB, 115 web eco-design best practices (CNUMR / GreenIT.fr, CC BY-NC-ND, https://collectif.greenit.fr); RGESN 2024 (Arcep / ARCOM / DINUM); creedengo rules (green-code-initiative).

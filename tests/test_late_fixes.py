"""Fixes from the review of 4 December: middleware passed by reference, router.route() chains, sensitive routes."""
from pathlib import Path

from audit import contracts
from audit.inventory import build_inventory
from audit.rules import endpoints, express


def _write(root: Path, files: dict) -> Path:
    for name, text in files.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


ADMIN_OLD = "const router = require('express').Router();\nrouter.get('/admin', (req, res) => res.send('ok'));\n" \
            "module.exports = router;\n"
ADMIN_NEW = "const router = require('express').Router();\n" \
            "function requireAdmin(req, res, next) { if (!req.session.admin) return res.sendStatus(403); next(); }\n" \
            "router.get('/admin', requireAdmin, (req, res) => res.send('ok'));\nmodule.exports = router;\n"


def test_a_middleware_passed_by_reference_counts_as_used(tmp_path):
    inv = build_inventory(_write(tmp_path, {"routes/admin.js": ADMIN_OLD}))
    assert contracts.check(inv, "routes/admin.js", ADMIN_OLD, ADMIN_NEW, 2, 2) == []


def test_a_function_nothing_uses_is_still_reported(tmp_path):
    inv = build_inventory(_write(tmp_path, {"routes/admin.js": ADMIN_OLD}))
    new = ADMIN_NEW.replace("router.get('/admin', requireAdmin, ", "router.get('/admin', ")
    assert contracts.check(inv, "routes/admin.js", ADMIN_OLD, new, 2, 2) == [
        "the patch adds requireAdmin() but nothing calls it"]


APP = {
    "package.json": '{"dependencies": {"express": "4.21.2"}}',
    "server.js": "const express = require('express');\nconst app = express();\n"
                 "app.use('/api', require('./routes/api'));\napp.use(express.static('public'));\napp.listen(3000);\n",
    "routes/api.js": "const router = require('express').Router();\n"
                     "router.route('/items')\n  .get((req, res) => res.json([]))\n  .post((req, res) => res.json({}));\n"
                     "module.exports = router;\n",
    "public/index.html": "<!DOCTYPE html><html lang=\"en\"><head><title>t</title></head><body><script>\n"
                         "fetch('/api/items');\nfetch('/api/items', { method: 'POST' });\n"
                         "fetch('/api/items', { method: 'DELETE' });\nfetch('/api/orders');\n</script></body></html>\n",
}


def test_router_route_chains_and_inline_require(tmp_path):
    inv = build_inventory(_write(tmp_path, APP))
    routes = endpoints.Routes(inv)
    assert ("get", "/api/items") in routes.routes and ("post", "/api/items") in routes.routes
    found = sorted((f.line, f.detail.split(" is called")[0]) for f in endpoints.run(inv))
    assert found == [(4, "DELETE /api/items"), (5, "GET /api/orders")]


def test_rate_limit_looks_at_whole_parts_of_the_path(tmp_path):
    files = {"package.json": '{"dependencies": {"express": "4.21.2"}}',
             "app.js": "const express = require('express');\nconst app = express();\n"
                       "app.post('/authors', h);\napp.post('/passer-commande', h);\n"
                       "app.post('/auth/login', h);\napp.post('/mot-de-passe-oublie', h);\n"}
    inv = build_inventory(_write(tmp_path, files))
    lines = sorted(f.line for f in express.run(inv) if f.rule == "sec.rate-limit")
    assert lines == [5, 6]

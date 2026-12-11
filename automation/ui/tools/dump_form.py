#!/usr/bin/env python3
"""Inspect an approved tenant page without submitting forms."""
import os
import pathlib
import sys
from urllib.parse import urlparse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPO = ROOT.parent
sys.path.insert(0, str(ROOT))

from playwright.sync_api import sync_playwright
from common.authorization import require_authorization
from common.guardrails import GuardrailError, Throttle, load_allowed_hosts, require_host_allowed, write_allowed

JS = """
() => [...document.querySelectorAll('input, select, textarea, button, a[href]')].map(el => {
  const id = el.id || '';
  let label = '';
  if (id) { const l = document.querySelector('label[for="' + CSS.escape(id) + '"]'); if (l) label = l.innerText.trim(); }
  if (!label) { const w = el.closest('label'); if (w) label = w.innerText.trim(); }
  const tag = el.tagName.toLowerCase();
  return {tag, type: el.getAttribute('type') || '', id,
    name: el.getAttribute('name') || '', label: label.slice(0, 60),
    placeholder: el.getAttribute('placeholder') || '', aria: el.getAttribute('aria-label') || '',
    required: !!el.required, maxlength: el.getAttribute('maxlength') || '',
    pattern: el.getAttribute('pattern') || '',
    text: (tag === 'button' || tag === 'a') ? el.innerText.trim().slice(0, 40) : '',
    href: el.getAttribute('href') || ''};
})
"""


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/login"
    base = os.environ.get("EVA_BASE_URL", "").strip()
    if not base:
        raise SystemExit("EVA_BASE_URL is required; no default application URL is configured.")
    hosts = load_allowed_hosts(ROOT / "config" / "allowed-hosts.json")
    require_host_allowed(base, hosts)
    parsed = urlparse(base)
    if parsed.path not in ("", "/") or parsed.query or parsed.fragment:
        raise SystemExit("EVA_BASE_URL must be the tenant origin only.")
    require_authorization(REPO / "docs" / "governance" / "AUTHORIZATION.md",
                          base, ["Automated UI testing"], allowed_hosts=hosts)
    throttle = Throttle(max(1.0, float(os.environ.get("EVA_MIN_INTERVAL", "1.0"))))
    target = base.rstrip("/") + "/" + path.lstrip("/")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        def guard(route):
            request = route.request
            parsed_url = urlparse(request.url)
            host = (parsed_url.hostname or "").lower()
            if parsed_url.scheme != "https" or host not in hosts or not write_allowed(request.method):
                route.abort()
                return
            if request.resource_type == "document":
                throttle.wait()
            route.continue_()

        context.route("**/*", guard)
        try:
            page.goto(target)
            page.wait_for_load_state("domcontentloaded")
            print(f"URL: {page.url}\nTitle: {page.title()}\n")
            for item in page.evaluate(JS):
                shown = {key: value for key, value in item.items() if value not in ("", False)}
                print(shown)
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    try:
        main()
    except GuardrailError as error:
        raise SystemExit(str(error)) from error

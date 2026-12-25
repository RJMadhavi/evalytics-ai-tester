# Offline QA handover

From the repository root, use Python 3.12 with the installed cloud tools.

```bash
source /workspace/.evalytics-tools/venv/bin/activate
export PYTHONPATH=automation
python -m pytest automation/common/tests -q
python -m pytest --collect-only automation/ui/tests/test_m02_authentication_bdd.py -q
/workspace/.evalytics-tools/node_modules/.bin/markdownlint-cli2 "**/*.md" "#node_modules"
```

If the environment is missing, create an isolated Python environment outside the checkout and install automation/requirements.txt. Install markdownlint-cli2 separately. Check the working directory and PYTHONPATH if imports fail.

Compare collected names with [the six bindings](traceability.md#scenario-bindings). Collection verifies discovery only. Read the [sprint record](sprints/sprint-03.md) for case outcomes. Investigate any change in IDs or scenario counts before updating totals.

Live startup remains unavailable. For a tenant change, obtain written scope, review the exact HTTPS origin with the maintainer and reconcile the profile and both allowlists before offline validation. Never substitute credentials for authorization. See [holds](BLOCKED.md).

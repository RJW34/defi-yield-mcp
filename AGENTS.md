# Agent Notes

This repository is a public, read-only MCP server for DefiLlama yield intelligence.

## Scope

- Keep the server informational only. Do not add wallet, exchange, transaction, signing, swap, trade, or portfolio-execution behavior.
- Default tests must be offline and deterministic.
- Live DefiLlama checks are manual owner-gated diagnostics, not default CI.
- Do not commit `.env`, local Claude configs, credentials, private endpoints, generated reports, build artifacts, or runtime caches.

## Verification

```powershell
py -3 -m compileall -q src tests
$env:PYTHONPATH='src'; py -3 -m unittest discover -s tests -v
py -3 -m build --wheel --no-isolation
```


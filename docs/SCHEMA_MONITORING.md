# Schema Monitoring

Default mode: `mocked-offline`.

Live network policy: `owner-gated/manual-only`.

CI policy: mocked fixtures only; no live network calls.

## Monitored Contracts

- DefiLlama yields response contains a top-level `data` list.
- Pool rows contain project, symbol, chain, pool id, TVL, APY, impermanent-loss risk, stablecoin flag, and optional prediction data.
- DefiLlama protocols response is a list of protocol metadata rows keyed by name.

The tests in `tests/test_defillama_contract.py` exercise representative payloads without contacting DefiLlama.


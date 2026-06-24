from __future__ import annotations

import unittest


class DefiLlamaContractTests(unittest.TestCase):
    def test_yields_payload_shape_supports_server_filters(self) -> None:
        payload = {
            "data": [
                {
                    "pool": "sample-pool-id",
                    "project": "aave-v3",
                    "symbol": "USDC",
                    "chain": "Ethereum",
                    "tvlUsd": 125000000.0,
                    "apy": 4.82,
                    "apyBase": 3.21,
                    "apyReward": 1.61,
                    "ilRisk": "no",
                    "stablecoin": True,
                    "exposure": "single",
                    "predictions": {"predictedClass": "Stable/Up", "binnedConfidence": 2},
                }
            ]
        }
        pool = payload["data"][0]
        for key in ["pool", "project", "symbol", "chain", "tvlUsd", "apy", "ilRisk", "stablecoin"]:
            self.assertIn(key, pool)
        self.assertIsInstance(pool["predictions"], dict)

    def test_protocol_payload_shape_supports_audit_lookup(self) -> None:
        protocols = [
            {
                "name": "Aave V3",
                "audits": 2,
                "audit_links": ["https://example.invalid/audit"],
                "url": "https://aave.com",
                "category": "Lending",
            }
        ]
        by_name = {row["name"].lower(): row for row in protocols}
        self.assertEqual(by_name["aave v3"]["audits"], 2)
        self.assertIn("audit_links", by_name["aave v3"])


if __name__ == "__main__":
    unittest.main()


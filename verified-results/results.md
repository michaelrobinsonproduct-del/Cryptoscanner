# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:24:10.880097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48227608931
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ebd5cec4d148be50c16249a44775a9d01b063f59 (atomic ledger/results publication)
**Ledger generation:** 3496 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04329 | 67.496 | 66.670 | +7.50% | +0.37% | 0.90x | 23.1 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | PAXG/USD | 3759.32 | 57.465 | 42.023 | +0.81% | +0.09% | 9.48x | 1.2 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 3 | W/USD | 0.007127 | 52.687 | 34.221 | +1.18% | +0.69% | 2.82x | 9.8 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.02573 | 46.646 | 56.027 | +8.70% | -0.70% | 0.41x | 42.6 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | AZTEC/USD | 0.008743 | 38.602 | 39.695 | +2.23% | +0.00% | 0.89x | 13.7 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1103 | 38.449 | 40.858 | +2.04% | +0.09% | 0.71x | 9.1 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XAUT/USD | 3761.8 | 36.257 | 37.350 | +0.83% | +0.04% | 0.87x | 0.5 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 8 | CAP/USD | 0.08523 | 29.154 | 29.748 | +2.22% | +0.52% | 0.68x | 33.4 | 2026-12-09T04:24:06.363495+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 66.670 | 0.04329 | +0.37% | 0.90x |
| 2 | FIGHT/USD | 56.027 | 0.02573 | -0.70% | 0.41x |
| 3 | PAXG/USD | 42.023 | 3759.32 | +0.09% | 9.48x |
| 4 | PONS/USD | 40.858 | 0.1103 | +0.09% | 0.71x |
| 5 | AZTEC/USD | 39.695 | 0.008743 | +0.00% | 0.89x |
| 6 | XAUT/USD | 37.350 | 3761.8 | +0.04% | 0.87x |
| 7 | W/USD | 34.221 | 0.007127 | +0.69% | 2.82x |
| 8 | CAP/USD | 29.748 | 0.08523 | +0.52% | 0.68x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 3496; predictions: 32770; observations: 2119303.
- Matured sampled outcomes across 1/6/24/48h: 92676; gap abstentions: 35413. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48227608931 · **Generation:** 3496 · **Legacy run:** 48227608931
**Main quote time:** 2026-12-09T04:24:10.880097+00:00 · **Legacy report time:** 2026-12-09T04:24:47.892860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04329 | 67.50 | +0.37% | 0.90x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 2 | PAXG/USD ⭐ | 3759.32 | 57.46 | +0.09% | 9.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | W/USD ⭐ | 0.007127 | 52.69 | +0.69% | 2.82x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 4 | FIGHT/USD | 0.02573 | 46.65 | -0.70% | 0.41x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 5 | AZTEC/USD | 0.008743 | 38.60 | +0.00% | 0.89x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | PONS/USD | 0.1103 | 38.45 | +0.09% | 0.71x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 7 | XAUT/USD | 3761.8 | 36.26 | +0.04% | 0.87x | WEAK 38/100 | HIGH 67/100 | Watch |
| 8 | CAP/USD | 0.08523 | 29.15 | +0.52% | 0.68x | WEAK 35/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3760.66 | 56.99 | +0.09% | 9.48x | 4052 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | W/USD ⭐ | 0.007127 | 38.28 | +0.69% | 2.82x | 1710 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PAXG/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

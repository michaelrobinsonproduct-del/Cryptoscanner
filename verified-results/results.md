# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:13:58.317654+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47862917764
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f92ddf79fed5d8472c00d86abf3b7d7d0a10c93c (atomic ledger/results publication)
**Ledger generation:** 3410 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.596 | 106.434 | 80.695 | +4.82% | +2.15% | 5.33x | 6.9 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | KAS/USD | 0.02773 | 96.403 | 82.714 | +6.29% | +0.11% | 2.31x | 3.6 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FHE/USD | 0.0207 | 85.544 | 63.027 | +6.26% | +1.50% | 7.58x | 24.2 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XMR/USD | 316.82 | 82.821 | 92.470 | +6.23% | -0.60% | 0.33x | 12.3 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | CT/USD | 0.1432 | 79.665 | 63.258 | +6.15% | +0.28% | 2.53x | 21.0 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | XBT/USD | 47882.8 | 75.874 | 77.539 | +3.23% | +0.38% | 0.64x | 0.1 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.671e-06 | 74.099 | 84.591 | +4.62% | -1.05% | 0.47x | 5.5 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ETH/USD | 1472.17 | 73.670 | 74.950 | +2.90% | +0.12% | 0.81x | 0.7 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79501 | 71.306 | 77.733 | +3.36% | -0.14% | 0.43x | 1.5 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | FIGHT/USD | 0.02238 | 70.214 | 64.594 | +10.96% | +1.78% | 0.67x | 36.0 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02515 | 69.535 | 71.950 | +7.39% | -0.47% | 0.99x | 15.9 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | BCH/USD | 187.89 | 61.617 | 66.127 | +4.16% | +0.02% | 0.54x | 10.1 | 2026-12-07T16:13:52.238504+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.470 | 316.82 | -0.60% | 0.33x |
| 2 | PEPE/USD | 84.591 | 3.671e-06 | -1.05% | 0.47x |
| 3 | KAS/USD | 82.714 | 0.02773 | +0.11% | 2.31x |
| 4 | VVV/USD | 80.695 | 24.596 | +2.15% | 5.33x |
| 5 | XRP/USD | 77.733 | 0.79501 | -0.14% | 0.43x |
| 6 | XBT/USD | 77.539 | 47882.8 | +0.38% | 0.64x |
| 7 | ETH/USD | 74.950 | 1472.17 | +0.12% | 0.81x |
| 8 | XPL/USD | 71.950 | 0.02515 | -0.47% | 0.99x |
| 9 | BCH/USD | 66.127 | 187.89 | +0.02% | 0.54x |
| 10 | FIGHT/USD | 64.594 | 0.02238 | +1.78% | 0.67x |
| 11 | CT/USD | 63.258 | 0.1432 | +0.28% | 2.53x |
| 12 | FHE/USD | 63.027 | 0.0207 | +1.50% | 7.58x |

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

- Persisted scans: 3410; predictions: 31844; observations: 2068264.
- Matured sampled outcomes across 1/6/24/48h: 90745; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 623 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47862917764 · **Generation:** 3410 · **Legacy run:** 47862917764
**Main quote time:** 2026-12-07T16:13:58.317654+00:00 · **Legacy report time:** 2026-12-07T16:14:39.825770+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.596 | 106.43 | +2.15% | 5.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | KAS/USD ⭐ | 0.02773 | 96.40 | +0.11% | 2.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | FHE/USD | 0.0207 | 85.54 | +1.50% | 7.58x | STRONG 88/100 | VERY_HIGH 79/100 | Watch |
| 4 | XMR/USD | 316.82 | 82.82 | -0.60% | 0.33x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 5 | CT/USD | 0.1432 | 79.67 | +0.28% | 2.53x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 6 | XBT/USD | 47882.8 | 75.87 | +0.38% | 0.64x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.671e-06 | 74.10 | -1.05% | 0.47x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 8 | ETH/USD | 1472.17 | 73.67 | +0.12% | 0.81x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.79501 | 71.31 | -0.14% | 0.43x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | FIGHT/USD | 0.02238 | 70.21 | +1.78% | 0.67x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 11 | XPL/USD | 0.02515 | 69.54 | -0.47% | 0.99x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 12 | BCH/USD | 187.89 | 61.62 | +0.02% | 0.54x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.461 | 96.64 | +2.15% | 5.33x | 8785 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | KAS/USD ⭐ | 0.02751 | 81.84 | +0.11% | 2.31x | 7453 | STRONG 86/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

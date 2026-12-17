# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T23:36:40.811976+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50183494832
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 054b2fb21f89b6bf7bdf574b62c56307806b18d9 (atomic ledger/results publication)
**Ledger generation:** 4536 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5585 | 104.708 | 94.296 | +6.00% | -0.92% | 4.54x | 5.4 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1437.9 | 104.439 | 94.909 | +5.82% | -1.09% | 5.03x | 1.7 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 3 | ADA/USD | 0.126803 | 99.121 | 88.238 | +5.27% | -0.82% | 7.01x | 7.3 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AAVE/USD | 91.59 | 98.398 | 88.891 | +6.13% | -1.10% | 4.72x | 5.5 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5711 | 94.797 | 84.197 | +7.01% | -0.88% | 4.09x | 1.8 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03503 | 91.995 | 93.538 | +7.75% | -0.34% | 1.02x | 2.9 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10236 | 91.840 | 91.772 | +5.95% | -0.36% | 1.19x | 9.8 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 7.46367 | 91.697 | 96.070 | +7.30% | -0.93% | 1.03x | 7.9 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.0677 | 85.353 | 83.639 | +7.72% | -1.31% | 1.83x | 16.3 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.7619 | 80.996 | 82.539 | +3.98% | -0.76% | 1.23x | 0.7 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XLM/USD | 0.119005 | 80.261 | 88.286 | +4.92% | -0.83% | 0.61x | 2.4 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LTC/USD | 41.16 | 79.393 | 69.433 | +2.24% | -0.91% | 2.45x | 2.4 | 2026-12-17T23:36:34.236821+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 96.070 | 7.46367 | -0.93% | 1.03x |
| 2 | ETH/USD | 94.909 | 1437.9 | -1.09% | 5.03x |
| 3 | SUI/USD | 94.296 | 0.5585 | -0.92% | 4.54x |
| 4 | NIGHT/USD | 93.538 | 0.03503 | -0.34% | 1.02x |
| 5 | ALGO/USD | 91.772 | 0.10236 | -0.36% | 1.19x |
| 6 | AAVE/USD | 88.891 | 91.59 | -1.10% | 4.72x |
| 7 | XLM/USD | 88.286 | 0.119005 | -0.83% | 0.61x |
| 8 | ADA/USD | 88.238 | 0.126803 | -0.82% | 7.01x |
| 9 | DOT/USD | 84.197 | 0.5711 | -0.88% | 4.09x |
| 10 | FARTCOIN/USD | 83.639 | 0.0677 | -1.31% | 1.83x |
| 11 | XRP/USD | 82.539 | 0.7619 | -0.76% | 1.23x |
| 12 | LTC/USD | 69.433 | 41.16 | -0.91% | 2.45x |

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

- Persisted scans: 4536; predictions: 44304; observations: 2741563.
- Matured sampled outcomes across 1/6/24/48h: 131762; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 988 (sampled only; not a success-rate estimate).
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

**Writer:** 50183494832 · **Generation:** 4536 · **Legacy run:** 50183494832
**Main quote time:** 2026-12-17T23:36:40.811976+00:00 · **Legacy report time:** 2026-12-17T23:37:17.885301+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5585 | 104.71 | -0.92% | 4.54x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1437.9 | 104.44 | -1.09% | 5.03x | STRONG 80/100 | HIGH 65/100 | Watch |
| 3 | ADA/USD | 0.126803 | 99.12 | -0.82% | 7.01x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | AAVE/USD | 91.59 | 98.40 | -1.10% | 4.72x | STRONG 79/100 | HIGH 65/100 | Watch |
| 5 | DOT/USD | 0.5711 | 94.80 | -0.88% | 4.09x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.03503 | 92.00 | -0.34% | 1.02x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD | 0.10236 | 91.84 | -0.36% | 1.19x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 7.46367 | 91.70 | -0.93% | 1.03x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 9 | FARTCOIN/USD | 0.0677 | 85.35 | -1.31% | 1.83x | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing |
| 10 | XRP/USD | 0.7619 | 81.00 | -0.76% | 1.23x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 11 | XLM/USD | 0.119005 | 80.26 | -0.83% | 0.61x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 12 | LTC/USD | 41.16 | 79.39 | -0.91% | 2.45x | STRONG 70/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

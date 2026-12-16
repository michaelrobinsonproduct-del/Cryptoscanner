# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:43:51.746615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49728234557
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f5281deaf5303ed8563c5930d6a3d782c691c409 (atomic ledger/results publication)
**Ledger generation:** 4343 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.5801 | 96.279 | 86.878 | +4.96% | +0.30% | 1.79x | 5.8 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1509 | 86.165 | 69.839 | +9.91% | +0.27% | 2.92x | 13.3 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | LTC/USD | 42.61 | 79.156 | 87.127 | +4.92% | -0.19% | 0.30x | 4.7 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | VVV/USD | 23.941 | 71.792 | 74.555 | +4.01% | -0.60% | 1.03x | 4.6 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 55.85 | 66.080 | 67.257 | +1.88% | -0.16% | 0.96x | 1.8 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8184 | 65.433 | 67.601 | +7.97% | -0.46% | 1.01x | 20.8 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | XMR/USD | 357.48 | 63.322 | 66.054 | +2.34% | -0.51% | 0.98x | 10.6 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1407.82 | 62.413 | 69.511 | +2.08% | -0.11% | 0.34x | 0.1 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 63.4 | 59.797 | 68.093 | +2.21% | -0.08% | 0.21x | 4.7 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0448561 | 59.356 | 55.017 | +1.76% | +0.07% | 1.40x | 0.6 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 44852.1 | 58.299 | 64.695 | +1.39% | -0.22% | 0.47x | 0.0 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.609 | 58.103 | 53.604 | +2.17% | +0.04% | 1.43x | 1.8 | 2026-12-16T05:43:45.117017+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 87.127 | 42.61 | -0.19% | 0.30x |
| 2 | TAO/USD | 86.878 | 151.5801 | +0.30% | 1.79x |
| 3 | VVV/USD | 74.555 | 23.941 | -0.60% | 1.03x |
| 4 | PONS/USD | 69.839 | 0.1509 | +0.27% | 2.92x |
| 5 | ETH/USD | 69.511 | 1407.82 | -0.11% | 0.34x |
| 6 | HYPE/USD | 68.093 | 63.4 | -0.08% | 0.21x |
| 7 | TRUMP/USD | 67.601 | 0.8184 | -0.46% | 1.01x |
| 8 | SOL/USD | 67.257 | 55.85 | -0.16% | 0.96x |
| 9 | XMR/USD | 66.054 | 357.48 | -0.51% | 0.98x |
| 10 | XBT/USD | 64.695 | 44852.1 | -0.22% | 0.47x |
| 11 | XDG/USD | 55.017 | 0.0448561 | +0.07% | 1.40x |
| 12 | AVAX/USD | 53.604 | 5.609 | +0.04% | 1.43x |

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

- Persisted scans: 4343; predictions: 42010; observations: 2625870.
- Matured sampled outcomes across 1/6/24/48h: 123731; gap abstentions: 39205. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49728234557 · **Generation:** 4343 · **Legacy run:** 49728234557
**Main quote time:** 2026-12-16T05:43:51.746615+00:00 · **Legacy report time:** 2026-12-16T05:44:15.714739+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.5801 | 96.28 | +0.30% | 1.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1509 | 86.16 | +0.27% | 2.92x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 3 | LTC/USD | 42.61 | 79.16 | -0.19% | 0.30x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | VVV/USD | 23.941 | 71.79 | -0.60% | 1.03x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 55.85 | 66.08 | -0.16% | 0.96x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | TRUMP/USD | 0.8184 | 65.43 | -0.46% | 1.01x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 7 | XMR/USD | 357.48 | 63.32 | -0.51% | 0.98x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | ETH/USD | 1407.82 | 62.41 | -0.11% | 0.34x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 63.4 | 59.80 | -0.08% | 0.21x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0448561 | 59.36 | +0.07% | 1.40x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 44852.1 | 58.30 | -0.22% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.609 | 58.10 | +0.04% | 1.43x | MODERATE 64/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.5744 | 89.06 | +0.30% | 1.79x | 8640 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1511 | 79.34 | +0.27% | 2.92x | 5119 | STRONG 90/100 | EXTREME 89/100 | Do nothing |
| 3 | XDG/USD ⭐ | 0.0448561 | 67.12 | +0.07% | 1.40x | 6267 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, PONS/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

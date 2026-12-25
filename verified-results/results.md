# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T16:56:22.379917+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51817191612
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 334ffd0ff5fa7a2eea9607485dc504425ebce803 (atomic ledger/results publication)
**Ledger generation:** 5395 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 395.53 | 80.335 | 67.239 | +2.96% | +0.78% | 1.92x | 17.0 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.08593 | 78.617 | 67.353 | +4.16% | +0.17% | 2.04x | 1.2 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.103559 | 69.201 | 68.600 | +8.04% | -1.87% | 1.99x | 26.3 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.03788 | 68.008 | 67.300 | +4.32% | +0.18% | 0.98x | 2.6 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.70728 | 67.568 | 72.591 | +7.45% | -0.66% | 0.83x | 32.3 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | XBT/USD | 49437 | 59.225 | 58.605 | +0.52% | +0.08% | 1.02x | 0.0 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1575.72 | 57.721 | 61.836 | +0.98% | +0.04% | 0.57x | 0.1 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CRV/USD | 0.13699 | 56.539 | 41.686 | +1.86% | -0.03% | 9.99x | 8.8 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | BNB/USD | 465.97 | 51.607 | 38.324 | +0.55% | +0.11% | 2.27x | 2.1 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81291 | 50.626 | 57.072 | +0.30% | +0.20% | 0.25x | 0.1 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4512 | 38.722 | 36.575 | +0.39% | +0.67% | 0.88x | 6.2 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5629 | 38.647 | 38.824 | +0.70% | +0.20% | 0.88x | 5.3 | 2026-12-25T16:56:16.011048+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 72.591 | 0.70728 | -0.66% | 0.83x |
| 2 | CAP/USD | 68.600 | 0.103559 | -1.87% | 1.99x |
| 3 | CC/USD | 67.353 | 0.08593 | +0.17% | 2.04x |
| 4 | NIGHT/USD | 67.300 | 0.03788 | +0.18% | 0.98x |
| 5 | XMR/USD | 67.239 | 395.53 | +0.78% | 1.92x |
| 6 | ETH/USD | 61.836 | 1575.72 | +0.04% | 0.57x |
| 7 | XBT/USD | 58.605 | 49437 | +0.08% | 1.02x |
| 8 | XRP/USD | 57.072 | 0.81291 | +0.20% | 0.25x |
| 9 | CRV/USD | 41.686 | 0.13699 | -0.03% | 9.99x |
| 10 | DOT/USD | 38.824 | 0.5629 | +0.20% | 0.88x |
| 11 | BNB/USD | 38.324 | 465.97 | +0.11% | 2.27x |
| 12 | PEARL/USD | 36.575 | 1.4512 | +0.67% | 0.88x |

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

- Persisted scans: 5395; predictions: 52427; observations: 3257995.
- Matured sampled outcomes across 1/6/24/48h: 156238; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51817191612 · **Generation:** 5395 · **Legacy run:** 51817191612
**Main quote time:** 2026-12-25T16:56:22.379917+00:00 · **Legacy report time:** 2026-12-25T16:56:52.934894+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 395.53 | 80.33 | +0.78% | 1.92x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08593 | 78.62 | +0.17% | 2.04x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.103559 | 69.20 | -1.87% | 1.99x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | NIGHT/USD | 0.03788 | 68.01 | +0.18% | 0.98x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD | 0.70728 | 67.57 | -0.66% | 0.83x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | XBT/USD ⭐ | 49437 | 59.22 | +0.08% | 1.02x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1575.72 | 57.72 | +0.04% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | CRV/USD | 0.13699 | 56.54 | -0.03% | 9.99x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | BNB/USD | 465.97 | 51.61 | +0.11% | 2.27x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | XRP/USD | 0.81291 | 50.63 | +0.20% | 0.25x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEARL/USD | 1.4512 | 38.72 | +0.67% | 0.88x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 12 | DOT/USD | 0.5629 | 38.65 | +0.20% | 0.88x | WEAK 39/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08593 | 92.65 | +0.17% | 2.04x | 8097 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 394.52 | 75.38 | +0.78% | 1.92x | 11243 | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49450.6 | 58.82 | +0.08% | 1.02x | 171921 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, CC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

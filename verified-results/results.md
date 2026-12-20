# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T20:52:02.657407+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50677648825
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 68ccb04b291b720f3b6bf41f1aaac1f622adff01 (atomic ledger/results publication)
**Ledger generation:** 4816 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.8743 | 88.641 | 74.013 | +7.75% | +0.11% | 2.41x | 10.1 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11077 | 87.311 | 84.741 | +6.02% | -1.12% | 1.82x | 9.9 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04105 | 78.966 | 78.127 | +5.23% | +0.79% | 0.69x | 2.4 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.54 | 67.808 | 64.573 | +1.58% | +0.57% | 1.04x | 3.0 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5397 | 67.347 | 69.746 | +5.28% | -0.09% | 0.81x | 2.6 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6589 | 67.153 | 69.308 | +9.74% | -0.08% | 0.82x | 16.7 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | XMR/USD | 386.38 | 57.483 | 64.174 | +1.59% | -0.06% | 0.36x | 3.9 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.95196 | 53.101 | 49.984 | +0.63% | +0.06% | 1.28x | 3.3 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | MODERATE 52/100 | HIGH 55/100 | Watch | WATCH |
| 9 | GEN/USD | 0.02477 | 34.492 | 43.876 | +3.42% | -0.88% | 0.50x | 24.2 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 12/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | RIVER/USD | 1.2051 | 29.325 | 31.059 | +0.63% | -0.26% | 0.95x | 11.6 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | PONS/USD | 0.1545 | 26.227 | 32.030 | +0.46% | -0.96% | 0.90x | 6.5 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | VET/USD | 0.004581 | 20.788 | 29.001 | +0.42% | -0.46% | 0.41x | 13.1 | 2026-12-20T20:51:56.367840+00:00 | Not calibrated | WEAK 10/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 84.741 | 0.11077 | -1.12% | 1.82x |
| 2 | NIGHT/USD | 78.127 | 0.04105 | +0.79% | 0.69x |
| 3 | PIEVERSE/USD | 74.013 | 3.8743 | +0.11% | 2.41x |
| 4 | PEARL/USD | 69.746 | 1.5397 | -0.09% | 0.81x |
| 5 | PROS/USD | 69.308 | 0.6589 | -0.08% | 0.82x |
| 6 | HYPE/USD | 64.573 | 67.54 | +0.57% | 1.04x |
| 7 | XMR/USD | 64.174 | 386.38 | -0.06% | 0.36x |
| 8 | LINK/USD | 49.984 | 7.95196 | +0.06% | 1.28x |
| 9 | GEN/USD | 43.876 | 0.02477 | -0.88% | 0.50x |
| 10 | PONS/USD | 32.030 | 0.1545 | -0.96% | 0.90x |
| 11 | RIVER/USD | 31.059 | 1.2051 | -0.26% | 0.95x |
| 12 | VET/USD | 29.001 | 0.004581 | -0.46% | 0.41x |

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

- Persisted scans: 4816; predictions: 47384; observations: 2909994.
- Matured sampled outcomes across 1/6/24/48h: 139956; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50677648825 · **Generation:** 4816 · **Legacy run:** 50677648825
**Main quote time:** 2026-12-20T20:52:02.657407+00:00 · **Legacy report time:** 2026-12-20T20:52:37.668448+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8743 | 88.64 | +0.11% | 2.41x | STRONG 94/100 | HIGH 66/100 | Watch |
| 2 | ALGO/USD | 0.11077 | 87.31 | -1.12% | 1.82x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 3 | NIGHT/USD | 0.04105 | 78.97 | +0.79% | 0.69x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 67.54 | 67.81 | +0.57% | 1.04x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | PEARL/USD | 1.5397 | 67.35 | -0.09% | 0.81x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 6 | PROS/USD | 0.6589 | 67.15 | -0.08% | 0.82x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | XMR/USD | 386.38 | 57.48 | -0.06% | 0.36x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LINK/USD ⭐ | 7.95196 | 53.10 | +0.06% | 1.28x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 9 | GEN/USD | 0.02477 | 34.49 | -0.88% | 0.50x | WEAK 12/100 | EXTREME 93/100 | Do nothing |
| 10 | RIVER/USD | 1.2051 | 29.32 | -0.26% | 0.95x | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | PONS/USD | 0.1545 | 26.23 | -0.96% | 0.90x | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | VET/USD | 0.004581 | 20.79 | -0.46% | 0.41x | WEAK 10/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.988 | 90.21 | +0.74% | 1.75x | 14752 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 3.8743 | 78.39 | +0.11% | 2.41x | 3257 | STRONG 94/100 | HIGH 60/100 | Watch |
| 3 | HYPE/USD ⭐ | 67.49 | 65.98 | +0.57% | 1.04x | 8025 | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD ⭐ | 7.94576 | 45.87 | +0.06% | 1.28x | 5492 | MODERATE 58/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, HYPE/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

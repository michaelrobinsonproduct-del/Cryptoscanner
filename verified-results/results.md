# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:24:01.532979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48140710345
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e1410d3d11e0b7d0565efb531ee180b17b9e402 (atomic ledger/results publication)
**Ledger generation:** 3443 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 339.49 | 96.166 | 98.674 | +7.49% | -0.49% | 0.99x | 2.7 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.745e-06 | 84.574 | 74.516 | +4.32% | -0.32% | 2.17x | 5.3 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.3035 | 84.101 | 68.126 | +10.16% | +2.02% | 1.59x | 19.8 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | AAVE/USD | 90.63 | 81.737 | 82.900 | +6.77% | -0.62% | 1.20x | 4.4 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ZEC/USD | 762.81 | 78.970 | 73.722 | +3.13% | -0.12% | 1.59x | 6.4 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.3578 | 74.398 | 63.609 | +7.91% | +0.25% | 1.95x | 33.2 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0488927 | 68.747 | 57.439 | +0.73% | -0.31% | 2.28x | 1.5 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 59.64 | 68.448 | 75.856 | +3.22% | -0.18% | 0.35x | 3.4 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.731 | 67.204 | 57.638 | +2.95% | -0.17% | 2.04x | 3.5 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.9898 | 65.077 | 66.687 | +2.12% | -0.17% | 0.92x | 6.4 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | BILL/USD | 0.004117 | 65.010 | 68.311 | +9.12% | +0.27% | 0.54x | 17.0 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | SOL/USD | 60.43 | 63.876 | 69.925 | +2.25% | -0.23% | 0.51x | 1.7 | 2026-12-08T19:23:54.683425+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 98.674 | 339.49 | -0.49% | 0.99x |
| 2 | AAVE/USD | 82.900 | 90.63 | -0.62% | 1.20x |
| 3 | HYPE/USD | 75.856 | 59.64 | -0.18% | 0.35x |
| 4 | PEPE/USD | 74.516 | 3.745e-06 | -0.32% | 2.17x |
| 5 | ZEC/USD | 73.722 | 762.81 | -0.12% | 1.59x |
| 6 | SOL/USD | 69.925 | 60.43 | -0.23% | 0.51x |
| 7 | BILL/USD | 68.311 | 0.004117 | +0.27% | 0.54x |
| 8 | ANTS/USD | 68.126 | 0.3035 | +2.02% | 1.59x |
| 9 | NEAR/USD | 66.687 | 2.9898 | -0.17% | 0.92x |
| 10 | PIEVERSE/USD | 63.609 | 4.3578 | +0.25% | 1.95x |
| 11 | AVAX/USD | 57.638 | 5.731 | -0.17% | 2.04x |
| 12 | XDG/USD | 57.439 | 0.0488927 | -0.31% | 2.28x |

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

- Persisted scans: 3443; predictions: 32236; observations: 2087864.
- Matured sampled outcomes across 1/6/24/48h: 91783; gap abstentions: 34746. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48140710345 · **Generation:** 3443 · **Legacy run:** 48140710345
**Main quote time:** 2026-12-08T19:24:01.532979+00:00 · **Legacy report time:** 2026-12-08T19:24:30.508069+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 339.49 | 96.17 | -0.49% | 0.99x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD | 3.745e-06 | 84.57 | -0.32% | 2.17x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | ANTS/USD ⭐ | 0.3035 | 84.10 | +2.02% | 1.59x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | AAVE/USD | 90.63 | 81.74 | -0.62% | 1.20x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | ZEC/USD | 762.81 | 78.97 | -0.12% | 1.59x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | PIEVERSE/USD ⭐ | 4.3578 | 74.40 | +0.25% | 1.95x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 7 | XDG/USD | 0.0488927 | 68.75 | -0.31% | 2.28x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 59.64 | 68.45 | -0.18% | 0.35x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | AVAX/USD | 5.731 | 67.20 | -0.17% | 2.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | NEAR/USD | 2.9898 | 65.08 | -0.17% | 0.92x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | BILL/USD | 0.004117 | 65.01 | +0.27% | 0.54x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 12 | SOL/USD | 60.43 | 63.88 | -0.23% | 0.51x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3041 | 80.23 | +2.02% | 1.59x | 10161 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 4.3578 | 75.66 | +0.25% | 1.95x | 2396 | STRONG 78/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ANTS/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

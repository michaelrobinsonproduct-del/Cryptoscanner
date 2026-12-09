# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:43:44.959272+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48197977756
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4aeabe575e55dd536f0867ef5dd1a8b20211427e (atomic ledger/results publication)
**Ledger generation:** 3475 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1123 | 75.889 | 62.670 | +2.37% | -0.36% | 4.61x | 17.8 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.83 | 75.265 | 60.181 | +0.86% | +0.02% | 4.51x | 1.7 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 35.05 | 68.495 | 54.349 | +0.31% | -0.17% | 3.38x | 5.7 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 347.94 | 58.672 | 53.064 | +0.32% | -0.77% | 1.95x | 8.4 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 59.99 | 57.175 | 57.802 | +0.52% | -0.02% | 0.95x | 1.7 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.09784 | 56.684 | 56.255 | +0.54% | -0.13% | 1.11x | 5.1 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 772.28 | 51.461 | 56.032 | +0.33% | -0.13% | 0.61x | 2.6 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XBT/USD | 47485.6 | 51.184 | 57.828 | +0.41% | +0.00% | 0.33x | 0.0 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.2868 | 51.174 | 54.616 | +0.29% | -0.03% | 0.67x | 4.8 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1433.87 | 49.779 | 57.656 | +0.38% | -0.05% | 0.23x | 0.1 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.04469 | 49.427 | 46.411 | +0.65% | +0.54% | 1.03x | 2.2 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ADA/USD | 0.128154 | 48.898 | 57.180 | +0.50% | -0.04% | 0.19x | 2.6 | 2026-12-09T00:43:35.472369+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 62.670 | 0.1123 | -0.36% | 4.61x |
| 2 | HYPE/USD | 60.181 | 59.83 | +0.02% | 4.51x |
| 3 | XBT/USD | 57.828 | 47485.6 | +0.00% | 0.33x |
| 4 | SOL/USD | 57.802 | 59.99 | -0.02% | 0.95x |
| 5 | ETH/USD | 57.656 | 1433.87 | -0.05% | 0.23x |
| 6 | ADA/USD | 57.180 | 0.128154 | -0.04% | 0.19x |
| 7 | ALGO/USD | 56.255 | 0.09784 | -0.13% | 1.11x |
| 8 | ZEC/USD | 56.032 | 772.28 | -0.13% | 0.61x |
| 9 | LINK/USD | 54.616 | 7.2868 | -0.03% | 0.67x |
| 10 | LTC/USD | 54.349 | 35.05 | -0.17% | 3.38x |
| 11 | XMR/USD | 53.064 | 347.94 | -0.77% | 1.95x |
| 12 | NIGHT/USD | 46.411 | 0.04469 | +0.54% | 1.03x |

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

- Persisted scans: 3475; predictions: 32611; observations: 2106812.
- Matured sampled outcomes across 1/6/24/48h: 92210; gap abstentions: 35178. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48197977756 · **Generation:** 3475 · **Legacy run:** 48197977756
**Main quote time:** 2026-12-09T00:43:44.959272+00:00 · **Legacy report time:** 2026-12-09T00:44:15.178073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1123 | 75.89 | -0.36% | 4.61x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | HYPE/USD | 59.83 | 75.26 | +0.02% | 4.51x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 35.05 | 68.49 | -0.17% | 3.38x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 347.94 | 58.67 | -0.77% | 1.95x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 59.99 | 57.18 | -0.02% | 0.95x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | ALGO/USD | 0.09784 | 56.68 | -0.13% | 1.11x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 772.28 | 51.46 | -0.13% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XBT/USD | 47485.6 | 51.18 | +0.00% | 0.33x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.2868 | 51.17 | -0.03% | 0.67x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ETH/USD | 1433.87 | 49.78 | -0.05% | 0.23x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NIGHT/USD | 0.04469 | 49.43 | +0.54% | 1.03x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | ADA/USD | 0.128154 | 48.90 | -0.04% | 0.19x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04977 | 67.15 | +0.73% | 2.40x | 19757 | STRONG 79/100 | HIGH 67/100 | Watch |
| 2 | APE/USD | 0.04121 | 62.97 | +1.18% | 2.92x | 8361 | STRONG 86/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:38:04.118162+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49590990842
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db02b53ce0b4a90ec0420df37aa7c0e92c8f8030 (atomic ledger/results publication)
**Ledger generation:** 4268 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09837 | 91.525 | 95.426 | +8.10% | -0.12% | 0.67x | 9.1 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.5897 | 73.058 | 74.102 | +9.31% | +1.36% | 0.22x | 14.5 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | INJ/USD | 4.734 | 68.486 | 54.701 | +2.40% | +0.11% | 2.33x | 6.3 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 22.178 | 65.087 | 61.224 | +3.06% | -1.08% | 1.93x | 16.7 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | VELO/USD | 0.002016 | 61.810 | 66.521 | +11.69% | +0.45% | 0.30x | 19.9 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07266 | 61.097 | 63.412 | +3.87% | -0.19% | 0.86x | 5.5 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.04147 | 58.947 | 26.165 | +0.80% | +4.25% | 2.15x | 31.4 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | MON/USD | 0.00752 | 57.753 | 57.364 | +3.44% | -1.31% | 1.70x | 13.3 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.120484 | 57.575 | 59.299 | +2.36% | -0.11% | 0.88x | 8.5 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | QNT/USD | 114.26 | 54.577 | 63.769 | +2.76% | -0.19% | 0.18x | 6.1 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 2.087 | 53.895 | 58.252 | +4.87% | +0.53% | 0.30x | 14.4 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 61.44 | 52.581 | 59.348 | +0.85% | +0.08% | 0.28x | 3.3 | 2026-12-15T16:37:55.766566+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.426 | 0.09837 | -0.12% | 0.67x |
| 2 | PEARL/USD | 74.102 | 1.5897 | +1.36% | 0.22x |
| 3 | VELO/USD | 66.521 | 0.002016 | +0.45% | 0.30x |
| 4 | QNT/USD | 63.769 | 114.26 | -0.19% | 0.18x |
| 5 | CC/USD | 63.412 | 0.07266 | -0.19% | 0.86x |
| 6 | VVV/USD | 61.224 | 22.178 | -1.08% | 1.93x |
| 7 | HYPE/USD | 59.348 | 61.44 | +0.08% | 0.28x |
| 8 | ADA/USD | 59.299 | 0.120484 | -0.11% | 0.88x |
| 9 | LIGHTER/USD | 58.252 | 2.087 | +0.53% | 0.30x |
| 10 | MON/USD | 57.364 | 0.00752 | -1.31% | 1.70x |
| 11 | INJ/USD | 54.701 | 4.734 | +0.11% | 2.33x |
| 12 | FIGHT/USD | 26.165 | 0.04147 | +4.25% | 2.15x |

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

- Persisted scans: 4268; predictions: 41128; observations: 2581213.
- Matured sampled outcomes across 1/6/24/48h: 121913; gap abstentions: 37883. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49590990842 · **Generation:** 4268 · **Legacy run:** 49590990842
**Main quote time:** 2026-12-15T16:38:04.118162+00:00 · **Legacy report time:** 2026-12-15T16:38:26.753916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09837 | 91.53 | -0.12% | 0.67x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | PEARL/USD | 1.5897 | 73.06 | +1.36% | 0.22x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 3 | INJ/USD ⭐ | 4.734 | 68.49 | +0.11% | 2.33x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 22.178 | 65.09 | -1.08% | 1.93x | MODERATE 48/100 | VERY_HIGH 71/100 | Watch |
| 5 | VELO/USD | 0.002016 | 61.81 | +0.45% | 0.30x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 6 | CC/USD | 0.07266 | 61.10 | -0.19% | 0.86x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | FIGHT/USD | 0.04147 | 58.95 | +4.25% | 2.15x | STRONG 74/100 | VERY_HIGH 82/100 | Watch |
| 8 | MON/USD | 0.00752 | 57.75 | -1.31% | 1.70x | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing |
| 9 | ADA/USD | 0.120484 | 57.57 | -0.11% | 0.88x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | QNT/USD | 114.26 | 54.58 | -0.19% | 0.18x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LIGHTER/USD | 2.087 | 53.89 | +0.53% | 0.30x | MODERATE 52/100 | EXTREME 88/100 | Do nothing |
| 12 | HYPE/USD | 61.44 | 52.58 | +0.08% | 0.28x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 4.734 | 65.37 | +0.11% | 2.33x | 5719 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

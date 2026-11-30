# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:54:54.520716+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46466325138
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8a061acd81e3b31e4ae96129a2431e59c680f508 (atomic ledger/results publication)
**Ledger generation:** 2469 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 776.06 | 89.626 | 76.339 | +3.42% | -0.34% | 4.92x | 5.2 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | BLESS/USD | 0.015224 | 76.880 | 65.081 | +10.54% | -0.64% | 4.04x | 27.6 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04932 | 62.476 | 69.904 | +5.27% | -0.22% | 0.37x | 6.1 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.725 | 61.700 | 47.063 | +2.26% | +0.28% | 2.33x | 5.5 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01716 | 57.239 | 70.531 | +9.44% | -1.40% | 0.37x | 11.7 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.968 | 56.879 | 57.114 | +0.47% | -0.06% | 1.01x | 2.4 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DOT/USD | 0.6401 | 55.729 | 42.289 | +1.49% | -0.31% | 7.97x | 1.6 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024728 | 51.614 | 53.928 | +3.66% | +0.29% | 0.62x | 4.9 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0577563 | 48.251 | 55.533 | +0.56% | +0.10% | 0.22x | 1.0 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DRV/USD | 0.37314 | 47.772 | 30.608 | +0.54% | +0.43% | 4.53x | 16.6 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.35 | 35.591 | 37.130 | +0.81% | +0.05% | 0.82x | 7.6 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 12 | CC/USD | 0.07465 | 33.325 | 34.782 | +0.40% | -0.07% | 0.89x | 6.7 | 2026-11-30T16:54:46.064922+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 76.339 | 776.06 | -0.34% | 4.92x |
| 2 | 2Z/USD | 70.531 | 0.01716 | -1.40% | 0.37x |
| 3 | SKY/USD | 69.904 | 0.04932 | -0.22% | 0.37x |
| 4 | BLESS/USD | 65.081 | 0.015224 | -0.64% | 4.04x |
| 5 | NEAR/USD | 57.114 | 2.968 | -0.06% | 1.01x |
| 6 | XDG/USD | 55.533 | 0.0577563 | +0.10% | 0.22x |
| 7 | SENT/USD | 53.928 | 0.024728 | +0.29% | 0.62x |
| 8 | TRUMP/USD | 47.063 | 0.725 | +0.28% | 2.33x |
| 9 | DOT/USD | 42.289 | 0.6401 | -0.31% | 7.97x |
| 10 | AAVE/USD | 37.130 | 92.35 | +0.05% | 0.82x |
| 11 | CC/USD | 34.782 | 0.07465 | -0.07% | 0.89x |
| 12 | DRV/USD | 30.608 | 0.37314 | +0.43% | 4.53x |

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

- Persisted scans: 2469; predictions: 21970; observations: 1496038.
- Matured sampled outcomes across 1/6/24/48h: 56981; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46466325138 · **Generation:** 2469 · **Legacy run:** 46466325138
**Main quote time:** 2026-11-30T16:54:54.520716+00:00 · **Legacy report time:** 2026-11-30T16:55:48.447800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 776.06 | 89.63 | -0.34% | 4.92x | STRONG 85/100 | HIGH 61/100 | Watch |
| 2 | BLESS/USD | 0.015224 | 76.88 | -0.64% | 4.04x | MODERATE 58/100 | VERY_HIGH 78/100 | Watch |
| 3 | SKY/USD | 0.04932 | 62.48 | -0.22% | 0.37x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 4 | TRUMP/USD | 0.725 | 61.70 | +0.28% | 2.33x | STRONG 86/100 | HIGH 60/100 | Watch |
| 5 | 2Z/USD | 0.01716 | 57.24 | -1.40% | 0.37x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 6 | NEAR/USD ⭐ | 2.968 | 56.88 | -0.06% | 1.01x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 7 | DOT/USD | 0.6401 | 55.73 | -0.31% | 7.97x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | SENT/USD | 0.024728 | 51.61 | +0.29% | 0.62x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 9 | XDG/USD | 0.0577563 | 48.25 | +0.10% | 0.22x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | DRV/USD | 0.37314 | 47.77 | +0.43% | 4.53x | STRONG 74/100 | HIGH 66/100 | Watch |
| 11 | AAVE/USD | 92.35 | 35.59 | +0.05% | 0.82x | WEAK 38/100 | HIGH 67/100 | Watch |
| 12 | CC/USD | 0.07465 | 33.33 | -0.07% | 0.89x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 776.91 | 84.82 | +0.31% | 1.41x | 25884 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9685 | 53.65 | +0.12% | 1.04x | 12491 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

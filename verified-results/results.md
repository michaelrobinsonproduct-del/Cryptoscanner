# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T14:27:23.299553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50313979411
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d6e6624d233b5bdf9a8711e01c4bd2b4eeae44f2 (atomic ledger/results publication)
**Ledger generation:** 4593 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.312 | 85.053 | 75.892 | +4.70% | +0.75% | 1.54x | 12.1 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00816 | 75.604 | 61.741 | +2.38% | +0.25% | 2.26x | 12.3 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002614 | 66.534 | 59.409 | +3.73% | +0.58% | 1.42x | 11.5 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2429 | 63.055 | 57.107 | +0.59% | +0.61% | 1.29x | 4.0 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.69 | 61.157 | 66.644 | +1.89% | +0.46% | 0.22x | 3.1 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STX/USD | 0.1844 | 60.050 | 66.676 | +5.73% | -0.49% | 0.58x | 16.3 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.5617 | 53.858 | 58.752 | +0.66% | +0.36% | 0.33x | 1.8 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CC/USD | 0.07451 | 50.770 | 50.874 | +1.80% | -0.48% | 1.23x | 2.7 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LINK/USD | 7.53204 | 48.245 | 57.675 | +1.11% | +0.05% | 0.03x | 5.8 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.280452 | 41.115 | 45.787 | +0.81% | +0.04% | 0.51x | 1.9 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 116.34 | 39.841 | 43.952 | +0.83% | +0.63% | 0.27x | 4.3 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64633 | 38.229 | 40.749 | +0.27% | -0.01% | 0.75x | 0.9 | 2026-12-18T14:27:16.958426+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 75.892 | 27.312 | +0.75% | 1.54x |
| 2 | STX/USD | 66.676 | 0.1844 | -0.49% | 0.58x |
| 3 | HYPE/USD | 66.644 | 63.69 | +0.46% | 0.22x |
| 4 | MON/USD | 61.741 | 0.00816 | +0.25% | 2.26x |
| 5 | PUMP/USD | 59.409 | 0.002614 | +0.58% | 1.42x |
| 6 | SUI/USD | 58.752 | 0.5617 | +0.36% | 0.33x |
| 7 | LINK/USD | 57.675 | 7.53204 | +0.05% | 0.03x |
| 8 | NEAR/USD | 57.107 | 2.2429 | +0.61% | 1.29x |
| 9 | CC/USD | 50.874 | 0.07451 | -0.48% | 1.23x |
| 10 | TRX/USD | 45.787 | 0.280452 | +0.04% | 0.51x |
| 11 | QNT/USD | 43.952 | 116.34 | +0.63% | 0.27x |
| 12 | AUD/USD | 40.749 | 0.64633 | -0.01% | 0.75x |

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

- Persisted scans: 4593; predictions: 44980; observations: 2775727.
- Matured sampled outcomes across 1/6/24/48h: 134525; gap abstentions: 41411. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50313979411 · **Generation:** 4593 · **Legacy run:** 50313979411
**Main quote time:** 2026-12-18T14:27:23.299553+00:00 · **Legacy report time:** 2026-12-18T14:28:00.609819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.312 | 85.05 | +0.75% | 1.54x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00816 | 75.60 | +0.25% | 2.26x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002614 | 66.53 | +0.58% | 1.42x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2429 | 63.05 | +0.61% | 1.29x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 63.69 | 61.16 | +0.46% | 0.22x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | STX/USD | 0.1844 | 60.05 | -0.49% | 0.58x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 7 | SUI/USD | 0.5617 | 53.86 | +0.36% | 0.33x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | CC/USD | 0.07451 | 50.77 | -0.48% | 1.23x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | LINK/USD | 7.53204 | 48.24 | +0.05% | 0.03x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.280452 | 41.12 | +0.04% | 0.51x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 116.34 | 39.84 | +0.63% | 0.27x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | AUD/USD | 0.64633 | 38.23 | -0.01% | 0.75x | WEAK 24/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 27.283 | 85.83 | +0.75% | 1.54x | 8400 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002614 | 75.60 | +0.58% | 1.42x | 3173 | STRONG 88/100 | HIGH 61/100 | Watch |
| 3 | MON/USD ⭐ | 0.00815 | 67.59 | +0.25% | 2.26x | 11269 | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.2429 | 55.80 | +0.61% | 1.29x | 15084 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, MON/USD, PUMP/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

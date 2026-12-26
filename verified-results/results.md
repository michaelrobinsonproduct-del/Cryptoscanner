# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T12:57:43.062192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51950080600
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 57212c8451df4346304a69b11b1a9ecee3f9fe70 (atomic ledger/results publication)
**Ledger generation:** 5475 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 176.5378 | 67.134 | 63.358 | +1.62% | +0.34% | 1.21x | 5.9 | 2026-12-26T12:57:38.767720+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00914 | 62.919 | 63.935 | +6.28% | -0.11% | 0.95x | 21.9 | 2026-12-26T12:57:38.767720+00:00 | Not calibrated | WEAK 26/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.0901 | 37.109 | 44.840 | +1.57% | -0.51% | 0.48x | 10.0 | 2026-12-26T12:57:38.767720+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | VVV/USD | 32.619 | 31.467 | 33.920 | +0.54% | +0.08% | 0.71x | 8.9 | 2026-12-26T12:57:38.767720+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | CAP/USD | 0.107169 | 29.125 | 39.159 | +2.28% | -0.64% | 0.31x | 31.9 | 2026-12-26T12:57:38.767720+00:00 | Not calibrated | WEAK 10/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 63.935 | 0.00914 | -0.11% | 0.95x |
| 2 | TAO/USD | 63.358 | 176.5378 | +0.34% | 1.21x |
| 3 | CC/USD | 44.840 | 0.0901 | -0.51% | 0.48x |
| 4 | CAP/USD | 39.159 | 0.107169 | -0.64% | 0.31x |
| 5 | VVV/USD | 33.920 | 32.619 | +0.08% | 0.71x |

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

- Persisted scans: 5475; predictions: 53041; observations: 3306234.
- Matured sampled outcomes across 1/6/24/48h: 159694; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51950080600 · **Generation:** 5475 · **Legacy run:** 51950080600
**Main quote time:** 2026-12-26T12:57:43.062192+00:00 · **Legacy report time:** 2026-12-26T12:58:07.111280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 176.5378 | 67.13 | +0.34% | 1.21x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | FUN/USD | 0.00914 | 62.92 | -0.11% | 0.95x | WEAK 26/100 | EXTREME 92/100 | Do nothing |
| 3 | CC/USD | 0.0901 | 37.11 | -0.51% | 0.48x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | VVV/USD | 32.619 | 31.47 | +0.08% | 0.71x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 5 | CAP/USD | 0.107169 | 29.13 | -0.64% | 0.31x | WEAK 10/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 176.3774 | 57.15 | +0.34% | 1.21x | 10763 | MODERATE 69/100 | HIGH 68/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

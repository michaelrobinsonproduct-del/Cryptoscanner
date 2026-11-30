# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T14:44:35.415745+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46441420561
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 304f0c31bda30cfa91d2a02e6d5903e08a65273e (atomic ledger/results publication)
**Ledger generation:** 2457 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.0794 | 92.197 | 71.141 | +9.88% | +1.21% | 9.66x | 18.9 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | 2Z/USD | 0.01673 | 86.066 | 70.162 | +6.70% | +0.18% | 3.67x | 12.0 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ME/USD | 0.0338 | 82.645 | 51.227 | +4.97% | +3.28% | 9.67x | 29.6 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 86/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | ZEC/USD | 762.67 | 73.788 | 63.475 | +1.63% | +1.10% | 1.48x | 5.9 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XNY/USD | 0.004784 | 69.453 | 60.028 | +6.91% | -1.11% | 3.17x | 31.3 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | ATOM/USD | 1.1929 | 64.419 | 44.588 | +2.69% | +0.97% | 3.87x | 11.8 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0581677 | 59.864 | 61.482 | +1.27% | +0.29% | 0.69x | 0.5 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04889 | 55.132 | 61.279 | +4.35% | -4.23% | 6.36x | 10.2 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SYRUP/USD | 0.07371 | 52.534 | 59.432 | +7.28% | +0.00% | 0.31x | 33.9 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | WIF/USD | 0.1376 | 51.013 | 33.854 | +0.81% | +1.03% | 2.20x | 7.3 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XLM/USD | 0.1228 | 49.481 | 50.023 | +0.64% | +0.45% | 0.72x | 2.1 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6415 | 48.705 | 43.782 | +1.71% | +0.63% | 1.18x | 1.6 | 2026-11-30T14:44:28.061064+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 71.141 | 0.0794 | +1.21% | 9.66x |
| 2 | 2Z/USD | 70.162 | 0.01673 | +0.18% | 3.67x |
| 3 | ZEC/USD | 63.475 | 762.67 | +1.10% | 1.48x |
| 4 | XDG/USD | 61.482 | 0.0581677 | +0.29% | 0.69x |
| 5 | SKY/USD | 61.279 | 0.04889 | -4.23% | 6.36x |
| 6 | XNY/USD | 60.028 | 0.004784 | -1.11% | 3.17x |
| 7 | SYRUP/USD | 59.432 | 0.07371 | +0.00% | 0.31x |
| 8 | ME/USD | 51.227 | 0.0338 | +3.28% | 9.67x |
| 9 | XLM/USD | 50.023 | 0.1228 | +0.45% | 0.72x |
| 10 | ATOM/USD | 44.588 | 1.1929 | +0.97% | 3.87x |
| 11 | DOT/USD | 43.782 | 0.6415 | +0.63% | 1.18x |
| 12 | WIF/USD | 33.854 | 0.1376 | +1.03% | 2.20x |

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

- Persisted scans: 2457; predictions: 21827; observations: 1488719.
- Matured sampled outcomes across 1/6/24/48h: 56440; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46441420561 · **Generation:** 2457 · **Legacy run:** 46441420561
**Main quote time:** 2026-11-30T14:44:35.415745+00:00 · **Legacy report time:** 2026-11-30T14:45:28.289431+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0794 | 92.20 | +1.21% | 9.66x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | 2Z/USD ⭐ | 0.01673 | 86.07 | +0.18% | 3.67x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | ME/USD | 0.0338 | 82.64 | +3.28% | 9.67x | STRONG 86/100 | EXTREME 89/100 | Do nothing |
| 4 | ZEC/USD ⭐ | 762.67 | 73.79 | +1.10% | 1.48x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | XNY/USD | 0.004784 | 69.45 | -1.11% | 3.17x | MODERATE 55/100 | EXTREME 89/100 | Do nothing |
| 6 | ATOM/USD ⭐ | 1.1929 | 64.42 | +0.97% | 3.87x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 7 | XDG/USD | 0.0581677 | 59.86 | +0.29% | 0.69x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | SKY/USD | 0.04889 | 55.13 | -4.23% | 6.36x | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SYRUP/USD | 0.07371 | 52.53 | +0.00% | 0.31x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 10 | WIF/USD | 0.1376 | 51.01 | +1.03% | 2.20x | STRONG 81/100 | HIGH 60/100 | Watch |
| 11 | XLM/USD | 0.1228 | 49.48 | +0.45% | 0.72x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.6415 | 48.70 | +0.63% | 1.18x | MODERATE 59/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0794 | 83.16 | +0.92% | 4.74x | 2526 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | 2Z/USD ⭐ | 0.01676 | 76.85 | +1.15% | 3.70x | 1639 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | ATOM/USD ⭐ | 1.1913 | 63.24 | +0.74% | 3.14x | 2564 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 4 | ZEC/USD ⭐ | 764.9 | 61.94 | +0.27% | 1.09x | 24536 | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | LUNA/USD | 4.741e-05 | 60.90 | +1.09% | 1.20x | 1135 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** USELESS/USD, 2Z/USD, ZEC/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

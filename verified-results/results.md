# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T14:36:38.908524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48802900132
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91a36c6c404d2ff9c194f7b901e2b3f63759b3cd (atomic ledger/results publication)
**Ledger generation:** 3802 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.025147 | 81.161 | 68.932 | +8.35% | +1.30% | 1.57x | 13.9 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3244 | 61.127 | 70.321 | +6.75% | -0.98% | 0.57x | 31.1 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09788 | 60.823 | 58.432 | +1.37% | +0.97% | 0.76x | 12.3 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 4 | LTC/USD | 36.8 | 59.620 | 67.243 | +2.14% | -1.39% | 0.93x | 5.4 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3698.3 | 57.017 | 42.165 | +1.13% | -0.03% | 2.94x | 0.5 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5468 | 56.494 | 48.812 | +2.57% | -0.47% | 2.00x | 5.5 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 7 | GBP/USD | 1.29395 | 53.921 | 56.683 | +0.27% | -0.04% | 0.74x | 0.5 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PONS/USD | 0.1166 | 52.732 | 55.629 | +10.42% | -0.76% | 1.09x | 42.9 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 21/100 | EXTREME 95/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3692.48 | 50.530 | 44.207 | +1.20% | -0.22% | 1.74x | 2.1 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02404 | 43.779 | 34.193 | +1.22% | -0.25% | 2.08x | 12.5 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65197 | 31.266 | 38.168 | +0.45% | -0.06% | 0.34x | 2.6 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TRUMP/USD | 0.7523 | 31.001 | 35.835 | +1.42% | -0.03% | 0.53x | 12.0 | 2026-12-11T14:36:30.584183+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 70.321 | 0.3244 | -0.98% | 0.57x |
| 2 | SENT/USD | 68.932 | 0.025147 | +1.30% | 1.57x |
| 3 | LTC/USD | 67.243 | 36.8 | -1.39% | 0.93x |
| 4 | ALGO/USD | 58.432 | 0.09788 | +0.97% | 0.76x |
| 5 | GBP/USD | 56.683 | 1.29395 | -0.04% | 0.74x |
| 6 | PONS/USD | 55.629 | 0.1166 | -0.76% | 1.09x |
| 7 | DOT/USD | 48.812 | 0.5468 | -0.47% | 2.00x |
| 8 | PAXG/USD | 44.207 | 3692.48 | -0.22% | 1.74x |
| 9 | XAUT/USD | 42.165 | 3698.3 | -0.03% | 2.94x |
| 10 | AUD/USD | 38.168 | 0.65197 | -0.06% | 0.34x |
| 11 | TRUMP/USD | 35.835 | 0.7523 | -0.03% | 0.53x |
| 12 | XDC/USD | 34.193 | 0.02404 | -0.25% | 2.08x |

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

- Persisted scans: 3802; predictions: 35875; observations: 2301345.
- Matured sampled outcomes across 1/6/24/48h: 102643; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48802900132 · **Generation:** 3802 · **Legacy run:** 48802900132
**Main quote time:** 2026-12-11T14:36:38.908524+00:00 · **Legacy report time:** 2026-12-11T14:37:18.761264+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025147 | 81.16 | +1.30% | 1.57x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 2 | GRASS/USD | 0.3244 | 61.13 | -0.98% | 0.57x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 3 | ALGO/USD | 0.09788 | 60.82 | +0.97% | 0.76x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 4 | LTC/USD | 36.8 | 59.62 | -1.39% | 0.93x | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | XAUT/USD | 3698.3 | 57.02 | -0.03% | 2.94x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 6 | DOT/USD | 0.5468 | 56.49 | -0.47% | 2.00x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 7 | GBP/USD | 1.29395 | 53.92 | -0.04% | 0.74x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PONS/USD | 0.1166 | 52.73 | -0.76% | 1.09x | WEAK 21/100 | EXTREME 95/100 | Do nothing |
| 9 | PAXG/USD | 3692.48 | 50.53 | -0.22% | 1.74x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | XDC/USD | 0.02404 | 43.78 | -0.25% | 2.08x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 11 | AUD/USD | 0.65197 | 31.27 | -0.06% | 0.34x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TRUMP/USD | 0.7523 | 31.00 | -0.03% | 0.53x | WEAK 16/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025116 | 76.73 | +1.30% | 1.57x | 4336 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

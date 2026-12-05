# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T02:30:04.989850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47467348943
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e9c26d4555b36fd57fda67fa2be7934885ac8bcf (atomic ledger/results publication)
**Ledger generation:** 3071 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03501 | 94.682 | 89.989 | +9.10% | -0.17% | 1.56x | 20.0 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | EUL/USD | 0.7458 | 73.576 | 63.924 | +12.00% | +1.30% | 1.32x | 26.9 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VELO/USD | 0.001976 | 73.564 | 63.225 | +5.67% | +3.03% | 0.52x | 15.2 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 98/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.6951 | 68.921 | 35.450 | +0.86% | +3.69% | 2.61x | 21.6 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | LTC/USD | 34.05 | 62.787 | 60.590 | +1.22% | +1.49% | 0.47x | 5.9 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003217 | 46.642 | 37.679 | +1.16% | +1.33% | 1.23x | 6.2 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ASTER/USD | 0.34321 | 41.235 | 38.265 | +0.81% | +0.28% | 1.15x | 10.8 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 8 | CT/USD | 0.1266 | 40.034 | 33.574 | +2.01% | -1.71% | 2.62x | 23.7 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | WEAK 40/100 | EXTREME 89/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04078 | 34.838 | 40.492 | +1.95% | +0.52% | 0.17x | 14.7 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TON/USD | 0.689 | 31.165 | 27.285 | +0.29% | +0.29% | 1.24x | 29.1 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | GALA/USD | 0.001085 | 20.989 | 25.284 | +0.46% | +0.37% | 0.39x | 18.5 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | BAT/USD | 0.05843 | 19.907 | 20.742 | +0.27% | +0.02% | 0.91x | 25.7 | 2026-12-05T02:29:55.689172+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 89.989 | 0.03501 | -0.17% | 1.56x |
| 2 | EUL/USD | 63.924 | 0.7458 | +1.30% | 1.32x |
| 3 | VELO/USD | 63.225 | 0.001976 | +3.03% | 0.52x |
| 4 | LTC/USD | 60.590 | 34.05 | +1.49% | 0.47x |
| 5 | SKY/USD | 40.492 | 0.04078 | +0.52% | 0.17x |
| 6 | ASTER/USD | 38.265 | 0.34321 | +0.28% | 1.15x |
| 7 | BILL/USD | 37.679 | 0.003217 | +1.33% | 1.23x |
| 8 | TRUMP/USD | 35.450 | 0.6951 | +3.69% | 2.61x |
| 9 | CT/USD | 33.574 | 0.1266 | -1.71% | 2.62x |
| 10 | TON/USD | 27.285 | 0.689 | +0.29% | 1.24x |
| 11 | GALA/USD | 25.284 | 0.001085 | +0.37% | 0.39x |
| 12 | BAT/USD | 20.742 | 0.05843 | +0.02% | 0.91x |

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

- Persisted scans: 3071; predictions: 27867; observations: 1862491.
- Matured sampled outcomes across 1/6/24/48h: 77138; gap abstentions: 30797. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47467348943 · **Generation:** 3071 · **Legacy run:** 47467348943
**Main quote time:** 2026-12-05T02:30:04.989850+00:00 · **Legacy report time:** 2026-12-05T02:30:32.788321+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03501 | 94.68 | -0.17% | 1.56x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 2 | EUL/USD ⭐ | 0.7458 | 73.58 | +1.30% | 1.32x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 3 | VELO/USD | 0.001976 | 73.56 | +3.03% | 0.52x | MODERATE 62/100 | EXTREME 98/100 | Do nothing |
| 4 | TRUMP/USD | 0.6951 | 68.92 | +3.69% | 2.61x | STRONG 79/100 | VERY_HIGH 77/100 | Watch |
| 5 | LTC/USD | 34.05 | 62.79 | +1.49% | 0.47x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | BILL/USD | 0.003217 | 46.64 | +1.33% | 1.23x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 7 | ASTER/USD | 0.34321 | 41.23 | +0.28% | 1.15x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 8 | CT/USD | 0.1266 | 40.03 | -1.71% | 2.62x | WEAK 40/100 | EXTREME 89/100 | Do nothing |
| 9 | SKY/USD | 0.04078 | 34.84 | +0.52% | 0.17x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 10 | TON/USD | 0.689 | 31.17 | +0.29% | 1.24x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 11 | GALA/USD | 0.001085 | 20.99 | +0.37% | 0.39x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 12 | BAT/USD | 0.05843 | 19.91 | +0.02% | 0.91x | WEAK 20/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EUL/USD ⭐ | 0.7458 | 72.81 | +1.21% | 1.43x | 2166 | STRONG 76/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** EUL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

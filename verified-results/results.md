# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T08:03:51.209254+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47062538876
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** a6b884c784343a12457362999e7690ed19508b43 (atomic ledger/results publication)
**Ledger generation:** 2833 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.08787 | 86.341 | 81.869 | +10.64% | +0.63% | 1.13x | 13.7 | 2026-12-03T08:03:49.481157+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XAUT/USD | 3647.4 | 49.782 | 34.946 | +0.42% | -0.03% | 3.36x | 0.8 | 2026-12-03T08:03:49.481157+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.784 | 48.743 | 43.915 | +1.08% | +0.21% | 1.38x | 5.1 | 2026-12-03T08:03:49.481157+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.0979 | 45.786 | 29.923 | +1.06% | +0.20% | 2.48x | 32.7 | 2026-12-03T08:03:49.481157+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PAXG/USD | 3647.27 | 33.854 | 42.354 | +0.49% | -0.03% | 0.17x | 1.6 | 2026-12-03T08:03:49.481157+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 81.869 | 0.08787 | +0.63% | 1.13x |
| 2 | TRUMP/USD | 43.915 | 0.784 | +0.21% | 1.38x |
| 3 | PAXG/USD | 42.354 | 3647.27 | -0.03% | 0.17x |
| 4 | XAUT/USD | 34.946 | 3647.4 | -0.03% | 3.36x |
| 5 | USELESS/USD | 29.923 | 0.0979 | +0.20% | 2.48x |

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

- Persisted scans: 2833; predictions: 25970; observations: 1718219.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26266. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47062538876 · **Generation:** 2833 · **Legacy run:** 47062538876
**Main quote time:** 2026-12-03T08:03:51.209254+00:00 · **Legacy report time:** 2026-12-03T08:04:48.082754+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08787 | 86.34 | +0.63% | 1.13x | STRONG 83/100 | HIGH 68/100 | Watch |
| 2 | XAUT/USD | 3647.4 | 49.78 | -0.03% | 3.36x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.784 | 48.74 | +0.21% | 1.38x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.0979 | 45.79 | +0.20% | 2.48x | STRONG 78/100 | HIGH 67/100 | Consider small entry |
| 5 | PAXG/USD | 3647.27 | 33.85 | -0.03% | 0.17x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08791 | 80.69 | +0.63% | 1.13x | 7314 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.09826 | 51.07 | +0.20% | 2.48x | 5274 | STRONG 81/100 | HIGH 67/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7856 | 44.95 | +0.21% | 1.38x | 6778 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, TRUMP/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T13:52:54.887401+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50815010390
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b957c268440fab7c310dd9fddeb8371d5b79a498 (atomic ledger/results publication)
**Ledger generation:** 4888 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02687 | 84.107 | 69.521 | +6.44% | +0.38% | 2.27x | 12.3 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3288 | 65.398 | 61.280 | +5.42% | -1.91% | 2.37x | 15.2 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 3.8051 | 51.540 | 32.447 | +0.99% | +0.82% | 5.22x | 15.6 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04544 | 49.208 | 43.201 | +1.93% | +0.13% | 1.53x | 4.4 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DCR/USD | 7.488 | 45.004 | 27.115 | +0.60% | +0.58% | 11.01x | 17.4 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | AUD/USD | 0.64815 | 43.475 | 38.468 | +0.27% | -0.01% | 1.50x | 1.5 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PROS/USD | 0.6841 | 42.882 | 38.740 | +2.50% | +0.77% | 1.03x | 21.9 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | GEN/USD | 0.02651 | 42.829 | 44.339 | +4.29% | -0.15% | 0.92x | 37.7 | 2026-12-21T13:52:51.543596+00:00 | Not calibrated | WEAK 11/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 69.521 | 0.02687 | +0.38% | 2.27x |
| 2 | ENSO/USD | 61.280 | 0.3288 | -1.91% | 2.37x |
| 3 | GEN/USD | 44.339 | 0.02651 | -0.15% | 0.92x |
| 4 | SKY/USD | 43.201 | 0.04544 | +0.13% | 1.53x |
| 5 | PROS/USD | 38.740 | 0.6841 | +0.77% | 1.03x |
| 6 | AUD/USD | 38.468 | 0.64815 | -0.01% | 1.50x |
| 7 | PIEVERSE/USD | 32.447 | 3.8051 | +0.82% | 5.22x |
| 8 | DCR/USD | 27.115 | 7.488 | +0.58% | 11.01x |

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

- Persisted scans: 4888; predictions: 47846; observations: 2953472.
- Matured sampled outcomes across 1/6/24/48h: 141038; gap abstentions: 47511. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50815010390 · **Generation:** 4888 · **Legacy run:** 50815010390
**Main quote time:** 2026-12-21T13:52:54.887401+00:00 · **Legacy report time:** 2026-12-21T13:53:36.048713+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.02687 | 84.11 | +0.38% | 2.27x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 2 | ENSO/USD | 0.3288 | 65.40 | -1.91% | 2.37x | MODERATE 58/100 | VERY_HIGH 83/100 | Do nothing |
| 3 | PIEVERSE/USD ⭐ | 3.8051 | 51.54 | +0.82% | 5.22x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 4 | SKY/USD ⭐ | 0.04544 | 49.21 | +0.13% | 1.53x | STRONG 70/100 | HIGH 60/100 | Watch |
| 5 | DCR/USD ⭐ | 7.488 | 45.00 | +0.58% | 11.01x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 6 | AUD/USD | 0.64815 | 43.48 | -0.01% | 1.50x | WEAK 42/100 | HIGH 61/100 | Watch |
| 7 | PROS/USD ⭐ | 0.6841 | 42.88 | +0.77% | 1.03x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 8 | GEN/USD | 0.02651 | 42.83 | -0.15% | 0.92x | WEAK 11/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6845 | 56.48 | +0.77% | 1.03x | 5375 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04544 | 55.00 | +0.13% | 1.53x | 2656 | STRONG 73/100 | HIGH 60/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.7873 | 40.66 | +0.82% | 5.22x | 2826 | STRONG 80/100 | HIGH 66/100 | Consider small entry |
| 4 | DCR/USD ⭐ | 7.488 | 39.93 | +0.58% | 11.01x | 3005 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, SKY/USD, DCR/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

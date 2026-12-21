# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:32:10.730876+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50869702170
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9acdafd5110d5bba7812cc8477ba219b6e3501b3 (atomic ledger/results publication)
**Ledger generation:** 4910 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00857 | 83.364 | 70.011 | +6.86% | +1.89% | 1.39x | 11.7 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04649 | 76.193 | 59.399 | +4.28% | +0.85% | 2.26x | 6.5 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | STRONG 93/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | GEN/USD | 0.0277 | 64.129 | 60.330 | +8.97% | +1.54% | 0.61x | 36.2 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.093108 | 53.959 | 41.348 | +1.49% | -0.48% | 2.82x | 0.1 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ENSO/USD | 0.3217 | 45.386 | 45.365 | +3.14% | +0.00% | 1.00x | 15.6 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | CC/USD | 0.07674 | 44.028 | 34.831 | +0.83% | +0.66% | 1.59x | 6.5 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 7 | AUD/USD | 0.64862 | 35.262 | 40.485 | +0.35% | +0.00% | 0.48x | 0.3 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PROS/USD | 0.6702 | 31.146 | 26.761 | +0.42% | +0.51% | 1.18x | 16.4 | 2026-12-21T18:32:06.280200+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.011 | 0.00857 | +1.89% | 1.39x |
| 2 | GEN/USD | 60.330 | 0.0277 | +1.54% | 0.61x |
| 3 | SKY/USD | 59.399 | 0.04649 | +0.85% | 2.26x |
| 4 | ENSO/USD | 45.365 | 0.3217 | +0.00% | 1.00x |
| 5 | CAP/USD | 41.348 | 0.093108 | -0.48% | 2.82x |
| 6 | AUD/USD | 40.485 | 0.64862 | +0.00% | 0.48x |
| 7 | CC/USD | 34.831 | 0.07674 | +0.66% | 1.59x |
| 8 | PROS/USD | 26.761 | 0.6702 | +0.51% | 1.18x |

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

- Persisted scans: 4910; predictions: 47976; observations: 2966760.
- Matured sampled outcomes across 1/6/24/48h: 141287; gap abstentions: 47931. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50869702170 · **Generation:** 4910 · **Legacy run:** 50869702170
**Main quote time:** 2026-12-21T18:32:10.730876+00:00 · **Legacy report time:** 2026-12-21T18:32:49.564880+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00857 | 83.36 | +1.89% | 1.39x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04649 | 76.19 | +0.85% | 2.26x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | GEN/USD | 0.0277 | 64.13 | +1.54% | 0.61x | MODERATE 47/100 | EXTREME 87/100 | Do nothing |
| 4 | CAP/USD | 0.093108 | 53.96 | -0.48% | 2.82x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 5 | ENSO/USD | 0.3217 | 45.39 | +0.00% | 1.00x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |
| 6 | CC/USD ⭐ | 0.07674 | 44.03 | +0.66% | 1.59x | STRONG 77/100 | HIGH 60/100 | Consider small entry |
| 7 | AUD/USD | 0.64862 | 35.26 | +0.00% | 0.48x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 8 | PROS/USD ⭐ | 0.6702 | 31.15 | +0.51% | 1.18x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04666 | 85.58 | +0.85% | 2.26x | 3953 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | FUN/USD ⭐ | 0.00859 | 77.74 | +1.89% | 1.39x | 2867 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 3 | CC/USD ⭐ | 0.07673 | 37.38 | +0.66% | 1.59x | 2626 | STRONG 74/100 | HIGH 60/100 | Watch |
| 4 | PROS/USD ⭐ | 0.6702 | 30.51 | +0.51% | 1.18x | 5624 | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FUN/USD, SKY/USD, CC/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

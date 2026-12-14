# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:57:19.388239+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49402414775
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e44edf098f951feacd8ef65c0bb7a4232b553171 (atomic ledger/results publication)
**Ledger generation:** 4164 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04118 | 76.586 | 79.004 | +7.21% | -1.44% | 1.48x | 17.0 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | FIGHT/USD | 0.04036 | 75.892 | 71.419 | +6.72% | +0.80% | 1.05x | 14.9 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | MON/USD | 0.00737 | 74.297 | 79.073 | +9.02% | +0.41% | 0.32x | 13.6 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LTC/USD | 40.3 | 74.040 | 57.417 | +0.70% | +0.32% | 3.48x | 5.0 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SAPIEN/USD | 0.03823 | 65.928 | 70.887 | +6.28% | -0.65% | 0.83x | 10.5 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 61.92 | 51.915 | 59.546 | +0.76% | +0.02% | 0.23x | 1.6 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.07109 | 48.773 | 42.133 | +1.37% | -0.01% | 1.67x | 5.6 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TRX/USD | 0.277885 | 42.727 | 42.025 | +0.61% | -0.04% | 1.09x | 0.0 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.12851 | 30.697 | 35.196 | +0.35% | -0.14% | 0.62x | 8.7 | 2026-12-14T21:57:13.235232+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.073 | 0.00737 | +0.41% | 0.32x |
| 2 | STRK/USD | 79.004 | 0.04118 | -1.44% | 1.48x |
| 3 | FIGHT/USD | 71.419 | 0.04036 | +0.80% | 1.05x |
| 4 | SAPIEN/USD | 70.887 | 0.03823 | -0.65% | 0.83x |
| 5 | HYPE/USD | 59.546 | 61.92 | +0.02% | 0.23x |
| 6 | LTC/USD | 57.417 | 40.3 | +0.32% | 3.48x |
| 7 | CC/USD | 42.133 | 0.07109 | -0.01% | 1.67x |
| 8 | TRX/USD | 42.025 | 0.277885 | -0.04% | 1.09x |
| 9 | CAP/USD | 35.196 | 0.12851 | -0.14% | 0.62x |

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

- Persisted scans: 4164; predictions: 40063; observations: 2519074.
- Matured sampled outcomes across 1/6/24/48h: 119276; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49402414775 · **Generation:** 4164 · **Legacy run:** 49402414775
**Main quote time:** 2026-12-14T21:57:19.388239+00:00 · **Legacy report time:** 2026-12-14T21:57:43.605623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04118 | 76.59 | -1.44% | 1.48x | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | FIGHT/USD ⭐ | 0.04036 | 75.89 | +0.80% | 1.05x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | MON/USD | 0.00737 | 74.30 | +0.41% | 0.32x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | LTC/USD ⭐ | 40.3 | 74.04 | +0.32% | 3.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SAPIEN/USD | 0.03823 | 65.93 | -0.65% | 0.83x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | HYPE/USD | 61.92 | 51.92 | +0.02% | 0.23x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.07109 | 48.77 | -0.01% | 1.67x | WEAK 44/100 | HIGH 66/100 | Watch |
| 8 | TRX/USD | 0.277885 | 42.73 | -0.04% | 1.09x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | CAP/USD | 0.12851 | 30.70 | -0.14% | 0.62x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.04036 | 74.11 | +0.80% | 1.05x | 2543 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 2 | LTC/USD ⭐ | 40.36 | 61.26 | +0.32% | 3.48x | 14766 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** FIGHT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

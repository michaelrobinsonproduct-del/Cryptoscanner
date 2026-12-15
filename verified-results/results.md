# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T07:07:58.806865+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49484723762
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8510cda81dc0fd45c37908581bb45e9511f6a1f4 (atomic ledger/results publication)
**Ledger generation:** 4220 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00777 | 86.031 | 80.246 | +6.88% | +0.26% | 1.45x | 12.9 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09342 | 65.767 | 59.416 | +2.66% | +1.11% | 1.08x | 10.7 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 3 | QNT/USD | 114.22 | 59.408 | 58.214 | +2.73% | +0.57% | 0.83x | 8.8 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XAUT/USD | 3681.6 | 54.861 | 39.534 | +0.95% | +0.07% | 6.20x | 0.3 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1003 | 48.341 | 39.131 | +0.80% | +0.80% | 1.52x | 20.0 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | INJ/USD | 4.7 | 41.319 | 48.305 | +1.67% | -0.47% | 0.53x | 8.5 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TRUST/USD | 0.08242 | 33.809 | 34.748 | +1.35% | +0.27% | 0.77x | 14.6 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | CC/USD | 0.07015 | 28.110 | 35.510 | +0.29% | +0.21% | 0.15x | 7.1 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SENT/USD | 0.022598 | 15.687 | 15.322 | +0.48% | +0.49% | 0.79x | 37.8 | 2026-12-15T07:07:53.622079+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.246 | 0.00777 | +0.26% | 1.45x |
| 2 | ALGO/USD | 59.416 | 0.09342 | +1.11% | 1.08x |
| 3 | QNT/USD | 58.214 | 114.22 | +0.57% | 0.83x |
| 4 | INJ/USD | 48.305 | 4.7 | -0.47% | 0.53x |
| 5 | XAUT/USD | 39.534 | 3681.6 | +0.07% | 6.20x |
| 6 | ENA/USD | 39.131 | 0.1003 | +0.80% | 1.52x |
| 7 | CC/USD | 35.510 | 0.07015 | +0.21% | 0.15x |
| 8 | TRUST/USD | 34.748 | 0.08242 | +0.27% | 0.77x |
| 9 | SENT/USD | 15.322 | 0.022598 | +0.49% | 0.79x |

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

- Persisted scans: 4220; predictions: 40558; observations: 2552786.
- Matured sampled outcomes across 1/6/24/48h: 121103; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49484723762 · **Generation:** 4220 · **Legacy run:** 49484723762
**Main quote time:** 2026-12-15T07:07:58.806865+00:00 · **Legacy report time:** 2026-12-15T07:08:28.327915+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00777 | 86.03 | +0.26% | 1.45x | STRONG 93/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09342 | 65.77 | +1.11% | 1.08x | STRONG 73/100 | HIGH 68/100 | Watch |
| 3 | QNT/USD | 114.22 | 59.41 | +0.57% | 0.83x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | XAUT/USD ⭐ | 3681.6 | 54.86 | +0.07% | 6.20x | STRONG 82/100 | HIGH 60/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1003 | 48.34 | +0.80% | 1.52x | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | INJ/USD | 4.7 | 41.32 | -0.47% | 0.53x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TRUST/USD | 0.08242 | 33.81 | +0.27% | 0.77x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 8 | CC/USD | 0.07015 | 28.11 | +0.21% | 0.15x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | SENT/USD | 0.022598 | 15.69 | +0.49% | 0.79x | WEAK 23/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00783 | 79.66 | +0.26% | 1.45x | 7412 | STRONG 85/100 | HIGH 67/100 | Watch |
| 2 | SAPIEN/USD | 0.04165 | 76.56 | +1.15% | 1.45x | 5932 | STRONG 78/100 | HIGH 66/100 | Watch |
| 3 | SYN/USD | 0.0744 | 73.13 | +2.36% | 3.01x | 1436 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09342 | 67.25 | +1.11% | 1.08x | 7284 | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | XAUT/USD ⭐ | 3681.6 | 43.83 | +0.07% | 6.20x | 1479 | STRONG 77/100 | HIGH 60/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1002 | 43.02 | +0.80% | 1.52x | 3617 | STRONG 77/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, ALGO/USD, XAUT/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T03:09:19.168541+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48461525877
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58cb84243588dc0a43140dde12ea5bf48193d22d (atomic ledger/results publication)
**Ledger generation:** 3623 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.07894 | 56.179 | 50.288 | +2.65% | +1.92% | 0.63x | 21.6 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | VVV/USD | 25.09 | 54.471 | 50.077 | +0.95% | +1.24% | 0.82x | 10.4 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | JUP/USD | 0.20546 | 44.722 | 29.381 | +0.68% | +0.07% | 3.25x | 14.1 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 4 | FET/USD | 0.0877 | 43.415 | 42.090 | +0.92% | +0.58% | 0.84x | 22.9 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4549 | 33.260 | 35.563 | +1.13% | -0.25% | 0.90x | 9.6 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | EUL/USD | 0.73 | 10.530 | 13.343 | +0.41% | -0.95% | 1.19x | 41.2 | 2026-12-10T03:09:14.703815+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 50.288 | 0.07894 | +1.92% | 0.63x |
| 2 | VVV/USD | 50.077 | 25.09 | +1.24% | 0.82x |
| 3 | FET/USD | 42.090 | 0.0877 | +0.58% | 0.84x |
| 4 | PEARL/USD | 35.563 | 1.4549 | -0.25% | 0.90x |
| 5 | JUP/USD | 29.381 | 0.20546 | +0.07% | 3.25x |
| 6 | EUL/USD | 13.343 | 0.73 | -0.95% | 1.19x |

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

- Persisted scans: 3623; predictions: 34058; observations: 2195120.
- Matured sampled outcomes across 1/6/24/48h: 95974; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 635 (sampled only; not a success-rate estimate).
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

**Writer:** 48461525877 · **Generation:** 3623 · **Legacy run:** 48461525877
**Main quote time:** 2026-12-10T03:09:19.168541+00:00 · **Legacy report time:** 2026-12-10T03:09:54.337641+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.07894 | 56.18 | +1.92% | 0.63x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |
| 2 | VVV/USD | 25.09 | 54.47 | +1.24% | 0.82x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | JUP/USD ⭐ | 0.20546 | 44.72 | +0.07% | 3.25x | STRONG 72/100 | HIGH 66/100 | Watch |
| 4 | FET/USD | 0.0877 | 43.41 | +0.58% | 0.84x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 5 | PEARL/USD | 1.4549 | 33.26 | -0.25% | 0.90x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | EUL/USD | 0.73 | 10.53 | -0.95% | 1.19x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD | 0.5393 | 42.25 | +0.30% | 1.37x | 10230 | MODERATE 66/100 | HIGH 55/100 | Watch |
| 2 | JUP/USD ⭐ | 0.20546 | 31.43 | +0.07% | 3.25x | 1690 | MODERATE 66/100 | HIGH 66/100 | Watch |

**Same-run overlap:** JUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

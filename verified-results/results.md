# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T13:41:20.449349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51955127480
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9687857d451f5d62339e89cb23497caf6699d102 (atomic ledger/results publication)
**Ledger generation:** 5478 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00919 | 78.161 | 65.060 | +6.86% | +0.00% | 2.31x | 21.8 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | TAO/USD | 177.6587 | 72.668 | 66.317 | +2.26% | +0.15% | 1.56x | 9.0 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 32.956 | 62.023 | 41.703 | +1.58% | +1.06% | 19.99x | 8.5 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 4 | CAP/USD | 0.107295 | 59.336 | 52.997 | +2.40% | +0.47% | 1.40x | 6.1 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.71802 | 51.822 | 49.633 | +1.81% | +0.68% | 0.88x | 14.1 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 6 | CC/USD | 0.09075 | 47.962 | 54.228 | +2.30% | -0.21% | 0.48x | 1.1 | 2026-12-26T13:41:16.054039+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 66.317 | 177.6587 | +0.15% | 1.56x |
| 2 | FUN/USD | 65.060 | 0.00919 | +0.00% | 2.31x |
| 3 | CC/USD | 54.228 | 0.09075 | -0.21% | 0.48x |
| 4 | CAP/USD | 52.997 | 0.107295 | +0.47% | 1.40x |
| 5 | DGAI/USD | 49.633 | 0.71802 | +0.68% | 0.88x |
| 6 | VVV/USD | 41.703 | 32.956 | +1.06% | 19.99x |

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

- Persisted scans: 5478; predictions: 53060; observations: 3308043.
- Matured sampled outcomes across 1/6/24/48h: 159787; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51955127480 · **Generation:** 5478 · **Legacy run:** 51955127480
**Main quote time:** 2026-12-26T13:41:20.449349+00:00 · **Legacy report time:** 2026-12-26T13:41:49.917878+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00919 | 78.16 | +0.00% | 2.31x | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 2 | TAO/USD ⭐ | 177.6587 | 72.67 | +0.15% | 1.56x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 32.956 | 62.02 | +1.06% | 19.99x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 4 | CAP/USD ⭐ | 0.107295 | 59.34 | +0.47% | 1.40x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | DGAI/USD | 0.71802 | 51.82 | +0.68% | 0.88x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 6 | CC/USD | 0.09075 | 47.96 | -0.21% | 0.48x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.107353 | 68.86 | +0.47% | 1.40x | 8082 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 177.6 | 66.44 | +0.15% | 1.56x | 10735 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 32.941 | 54.52 | +1.06% | 19.99x | 2955 | STRONG 92/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TAO/USD, VVV/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T06:50:40.568848+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52070619866
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d926d8bf0c13b57f9ee660558322912dc3320217 (atomic ledger/results publication)
**Ledger generation:** 5548 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06704 | 90.087 | 76.176 | +9.88% | +1.36% | 1.71x | 13.4 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 809.01 | 71.156 | 58.689 | +0.67% | +0.22% | 2.14x | 2.0 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.1087 | 63.562 | 53.747 | +2.39% | +0.84% | 1.56x | 7.4 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.2489 | 52.777 | 50.774 | +3.21% | +0.24% | 1.08x | 8.0 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 5 | BNB/USD | 468.67 | 49.821 | 34.469 | +0.44% | +0.07% | 4.25x | 3.4 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.039 | 45.299 | 49.921 | +1.72% | +0.05% | 0.51x | 2.6 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.5791 | 37.481 | 42.331 | +0.77% | +0.16% | 0.43x | 5.0 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CC/USD | 0.09068 | 35.726 | 33.651 | +0.44% | -0.43% | 1.42x | 7.7 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | WEAK 38/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.69264 | 34.083 | 33.799 | +0.52% | +0.11% | 0.97x | 25.7 | 2026-12-27T06:50:34.809504+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.176 | 0.06704 | +1.36% | 1.71x |
| 2 | ZEC/USD | 58.689 | 809.01 | +0.22% | 2.14x |
| 3 | ALGO/USD | 53.747 | 0.1087 | +0.84% | 1.56x |
| 4 | RIVER/USD | 50.774 | 1.2489 | +0.24% | 1.08x |
| 5 | NIGHT/USD | 49.921 | 0.039 | +0.05% | 0.51x |
| 6 | UNI/USD | 42.331 | 4.5791 | +0.16% | 0.43x |
| 7 | BNB/USD | 34.469 | 468.67 | +0.07% | 4.25x |
| 8 | DGAI/USD | 33.799 | 0.69264 | +0.11% | 0.97x |
| 9 | CC/USD | 33.651 | 0.09068 | -0.43% | 1.42x |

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

- Persisted scans: 5548; predictions: 53452; observations: 3350287.
- Matured sampled outcomes across 1/6/24/48h: 162127; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52070619866 · **Generation:** 5548 · **Legacy run:** 52070619866
**Main quote time:** 2026-12-27T06:50:40.568848+00:00 · **Legacy report time:** 2026-12-27T06:51:01.656879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06704 | 90.09 | +1.36% | 1.71x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 809.01 | 71.16 | +0.22% | 2.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.1087 | 63.56 | +0.84% | 1.56x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | RIVER/USD ⭐ | 1.2489 | 52.78 | +0.24% | 1.08x | STRONG 71/100 | HIGH 67/100 | Watch |
| 5 | BNB/USD ⭐ | 468.67 | 49.82 | +0.07% | 4.25x | STRONG 80/100 | HIGH 60/100 | Watch |
| 6 | NIGHT/USD | 0.039 | 45.30 | +0.05% | 0.51x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 4.5791 | 37.48 | +0.16% | 0.43x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 8 | CC/USD | 0.09068 | 35.73 | -0.43% | 1.42x | WEAK 38/100 | HIGH 66/100 | Watch |
| 9 | DGAI/USD | 0.69264 | 34.08 | +0.11% | 0.97x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06704 | 81.65 | +1.36% | 1.71x | 6206 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD | 1581.02 | 62.40 | +0.11% | 6.17x | 28744 | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10862 | 60.97 | +0.84% | 1.56x | 4467 | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 4 | RIVER/USD ⭐ | 1.2489 | 58.95 | +0.24% | 1.08x | 2156 | STRONG 74/100 | HIGH 67/100 | Watch |
| 5 | ZEC/USD ⭐ | 809.05 | 58.36 | +0.22% | 2.14x | 14128 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 468.67 | 42.35 | +0.07% | 4.25x | 2361 | STRONG 76/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STRK/USD, ZEC/USD, ALGO/USD, RIVER/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T22:56:42.823574+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52183694362
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 424d40d5cbfd31791485069442a280b0a7435c9b (atomic ledger/results publication)
**Ledger generation:** 5614 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3467 | 80.422 | 72.678 | +11.30% | +0.53% | 1.51x | 9.6 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003386 | 75.232 | 80.133 | +8.21% | +0.36% | 0.33x | 5.9 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XMR/USD | 400.37 | 72.724 | 73.882 | +2.89% | -0.03% | 0.90x | 2.7 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71524 | 67.094 | 65.151 | +3.79% | +0.21% | 1.09x | 8.8 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1584.57 | 66.668 | 57.829 | +0.41% | +0.27% | 1.75x | 0.1 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03963 | 66.253 | 66.119 | +3.36% | +0.33% | 0.85x | 5.1 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 49500.7 | 60.926 | 57.867 | +0.41% | +0.09% | 1.26x | 0.0 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 8 | EUL/USD | 0.7054 | 36.315 | 38.853 | +1.13% | -0.01% | 0.75x | 1.4 | 2026-12-27T22:56:38.782014+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 80.133 | 0.003386 | +0.36% | 0.33x |
| 2 | XMR/USD | 73.882 | 400.37 | -0.03% | 0.90x |
| 3 | RIVER/USD | 72.678 | 1.3467 | +0.53% | 1.51x |
| 4 | NIGHT/USD | 66.119 | 0.03963 | +0.33% | 0.85x |
| 5 | DGAI/USD | 65.151 | 0.71524 | +0.21% | 1.09x |
| 6 | XBT/USD | 57.867 | 49500.7 | +0.09% | 1.26x |
| 7 | ETH/USD | 57.829 | 1584.57 | +0.27% | 1.75x |
| 8 | EUL/USD | 38.853 | 0.7054 | -0.01% | 0.75x |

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

- Persisted scans: 5614; predictions: 54225; observations: 3390151.
- Matured sampled outcomes across 1/6/24/48h: 164608; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52183694362 · **Generation:** 5614 · **Legacy run:** 52183694362
**Main quote time:** 2026-12-27T22:56:42.823574+00:00 · **Legacy report time:** 2026-12-27T22:57:08.042491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3467 | 80.42 | +0.53% | 1.51x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | PUMP/USD | 0.003386 | 75.23 | +0.36% | 0.33x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | XMR/USD | 400.37 | 72.72 | -0.03% | 0.90x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.71524 | 67.09 | +0.21% | 1.09x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1584.57 | 66.67 | +0.27% | 1.75x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD | 0.03963 | 66.25 | +0.33% | 0.85x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 49500.7 | 60.93 | +0.09% | 1.26x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 8 | EUL/USD | 0.7054 | 36.31 | -0.01% | 0.75x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71563 | 77.01 | +0.21% | 1.09x | 39617 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.3468 | 75.13 | +0.53% | 1.51x | 2757 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49500.5 | 58.20 | +0.09% | 1.26x | 121603 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1584.68 | 56.38 | +0.27% | 1.75x | 33392 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD | 60.04 | 48.52 | +0.17% | 1.07x | 23587 | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | UNI/USD | 4.5548 | 40.05 | +0.28% | 2.53x | 6234 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** RIVER/USD, DGAI/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T15:01:34.995227+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52125413715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 09d4c707767b1c5d2d03ce3b0f90ae30d5f5a340 (atomic ledger/results publication)
**Ledger generation:** 5581 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 4.6526 | 67.794 | 66.285 | +6.12% | +1.05% | 0.63x | 18.8 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03913 | 65.390 | 53.694 | +2.06% | -0.66% | 5.06x | 2.6 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49817.3 | 60.823 | 62.362 | +1.05% | -0.13% | 0.91x | 0.0 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 60.44 | 60.035 | 60.247 | +0.87% | -0.20% | 1.08x | 1.7 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1593.84 | 57.587 | 61.941 | +1.00% | -0.09% | 0.61x | 0.1 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.71119 | 55.992 | 52.246 | +3.21% | +0.65% | 1.05x | 26.5 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | CC/USD | 0.09092 | 50.624 | 37.926 | +0.71% | +0.60% | 1.97x | 2.2 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ZEC/USD | 809.2 | 50.063 | 58.608 | +0.69% | -0.16% | 0.23x | 2.5 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.5953 | 47.897 | 49.384 | +1.13% | -0.25% | 0.98x | 5.7 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LTC/USD | 42.69 | 46.168 | 53.427 | +1.21% | -0.16% | 0.36x | 2.3 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.85898 | 38.371 | 41.135 | +0.55% | -0.16% | 0.80x | 3.7 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5743 | 38.234 | 47.028 | +0.72% | -0.10% | 0.17x | 1.7 | 2026-12-27T15:01:27.401774+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 66.285 | 4.6526 | +1.05% | 0.63x |
| 2 | XBT/USD | 62.362 | 49817.3 | -0.13% | 0.91x |
| 3 | ETH/USD | 61.941 | 1593.84 | -0.09% | 0.61x |
| 4 | SOL/USD | 60.247 | 60.44 | -0.20% | 1.08x |
| 5 | ZEC/USD | 58.608 | 809.2 | -0.16% | 0.23x |
| 6 | NIGHT/USD | 53.694 | 0.03913 | -0.66% | 5.06x |
| 7 | LTC/USD | 53.427 | 42.69 | -0.16% | 0.36x |
| 8 | DGAI/USD | 52.246 | 0.71119 | +0.65% | 1.05x |
| 9 | UNI/USD | 49.384 | 4.5953 | -0.25% | 0.98x |
| 10 | SUI/USD | 47.028 | 0.5743 | -0.10% | 0.17x |
| 11 | LINK/USD | 41.135 | 7.85898 | -0.16% | 0.80x |
| 12 | CC/USD | 37.926 | 0.09092 | +0.60% | 1.97x |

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

- Persisted scans: 5581; predictions: 53844; observations: 3370219.
- Matured sampled outcomes across 1/6/24/48h: 163261; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52125413715 · **Generation:** 5581 · **Legacy run:** 52125413715
**Main quote time:** 2026-12-27T15:01:34.995227+00:00 · **Legacy report time:** 2026-12-27T15:01:58.418406+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.6526 | 67.79 | +1.05% | 0.63x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 2 | NIGHT/USD | 0.03913 | 65.39 | -0.66% | 5.06x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49817.3 | 60.82 | -0.13% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD | 60.44 | 60.03 | -0.20% | 1.08x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1593.84 | 57.59 | -0.09% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | DGAI/USD ⭐ | 0.71119 | 55.99 | +0.65% | 1.05x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 7 | CC/USD | 0.09092 | 50.62 | +0.60% | 1.97x | STRONG 70/100 | HIGH 60/100 | Watch |
| 8 | ZEC/USD | 809.2 | 50.06 | -0.16% | 0.23x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | UNI/USD | 4.5953 | 47.90 | -0.25% | 0.98x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | LTC/USD | 42.69 | 46.17 | -0.16% | 0.36x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LINK/USD | 7.85898 | 38.37 | -0.16% | 0.80x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 12 | SUI/USD | 0.5743 | 38.23 | -0.10% | 0.17x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.71163 | 71.23 | +0.65% | 1.05x | 37778 | STRONG 76/100 | HIGH 68/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

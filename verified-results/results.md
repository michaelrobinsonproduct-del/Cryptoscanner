# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T20:36:34.119730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48869342649
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b5cc6518193257388c17377c1d74ea964eb74f94 (atomic ledger/results publication)
**Ledger generation:** 3829 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.13 | 105.841 | 94.488 | +5.83% | -0.73% | 3.91x | 2.6 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10042 | 96.450 | 79.495 | +4.00% | +0.39% | 9.49x | 7.0 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.121979 | 94.426 | 77.252 | +4.00% | +0.43% | 3.11x | 5.2 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PONS/USD | 0.1177 | 79.560 | 71.846 | +11.46% | +0.77% | 1.39x | 8.5 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3255 | 78.283 | 75.434 | +7.11% | +0.12% | 1.22x | 18.4 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025498 | 76.291 | 70.383 | +9.86% | +0.12% | 1.53x | 11.4 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.5394 | 67.123 | 65.329 | +5.01% | +0.32% | 1.02x | 10.4 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5745 | 65.323 | 59.408 | +0.75% | +0.35% | 1.42x | 1.7 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BCH/USD | 187.63 | 60.630 | 56.353 | +3.25% | +0.35% | 1.25x | 6.9 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PAXG/USD | 3698.73 | 46.492 | 50.701 | +1.37% | +0.12% | 0.52x | 0.6 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.642 | 46.023 | 39.624 | +1.06% | +0.30% | 1.49x | 5.3 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ADA/USD | 0.124914 | 43.163 | 47.650 | +0.51% | +0.30% | 0.40x | 5.3 | 2026-12-11T20:36:25.380754+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 94.488 | 38.13 | -0.73% | 3.91x |
| 2 | ALGO/USD | 79.495 | 0.10042 | +0.39% | 9.49x |
| 3 | XLM/USD | 77.252 | 0.121979 | +0.43% | 3.11x |
| 4 | GRASS/USD | 75.434 | 0.3255 | +0.12% | 1.22x |
| 5 | PONS/USD | 71.846 | 0.1177 | +0.77% | 1.39x |
| 6 | SENT/USD | 70.383 | 0.025498 | +0.12% | 1.53x |
| 7 | PEARL/USD | 65.329 | 1.5394 | +0.32% | 1.02x |
| 8 | SUI/USD | 59.408 | 0.5745 | +0.35% | 1.42x |
| 9 | BCH/USD | 56.353 | 187.63 | +0.35% | 1.25x |
| 10 | PAXG/USD | 50.701 | 3698.73 | +0.12% | 0.52x |
| 11 | ADA/USD | 47.650 | 0.124914 | +0.30% | 0.40x |
| 12 | AVAX/USD | 39.624 | 5.642 | +0.30% | 1.49x |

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

- Persisted scans: 3829; predictions: 36199; observations: 2317526.
- Matured sampled outcomes across 1/6/24/48h: 104018; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 739 (sampled only; not a success-rate estimate).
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

**Writer:** 48869342649 · **Generation:** 3829 · **Legacy run:** 48869342649
**Main quote time:** 2026-12-11T20:36:34.119730+00:00 · **Legacy report time:** 2026-12-11T20:37:18.843283+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.13 | 105.84 | -0.73% | 3.91x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10042 | 96.45 | +0.39% | 9.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.121979 | 94.43 | +0.43% | 3.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1177 | 79.56 | +0.77% | 1.39x | STRONG 95/100 | HIGH 67/100 | Watch |
| 5 | GRASS/USD ⭐ | 0.3255 | 78.28 | +0.12% | 1.22x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 6 | SENT/USD ⭐ | 0.025498 | 76.29 | +0.12% | 1.53x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.5394 | 67.12 | +0.32% | 1.02x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 8 | SUI/USD | 0.5745 | 65.32 | +0.35% | 1.42x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | BCH/USD ⭐ | 187.63 | 60.63 | +0.35% | 1.25x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | PAXG/USD | 3698.73 | 46.49 | +0.12% | 0.52x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.642 | 46.02 | +0.30% | 1.49x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 12 | ADA/USD | 0.124914 | 43.16 | +0.30% | 0.40x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122021 | 95.62 | +0.43% | 3.11x | 10434 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10035 | 93.27 | +0.39% | 9.49x | 16902 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FIGHT/USD | 0.03291 | 82.11 | +0.40% | 5.60x | 4580 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.3255 | 77.04 | +0.12% | 1.22x | 3029 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 5 | SENT/USD ⭐ | 0.025548 | 76.39 | +0.12% | 1.53x | 5571 | STRONG 83/100 | HIGH 67/100 | Watch |
| 6 | PONS/USD ⭐ | 0.1177 | 74.51 | +0.77% | 1.39x | 3734 | STRONG 92/100 | HIGH 67/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.5399 | 74.33 | +0.32% | 1.02x | 7661 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 8 | BCH/USD ⭐ | 188 | 73.71 | +0.35% | 1.25x | 2339 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, XLM/USD, PONS/USD, GRASS/USD, SENT/USD, PEARL/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

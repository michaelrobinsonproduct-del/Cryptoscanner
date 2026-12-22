# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T16:18:39.495288+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51106560526
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d6fcd0b307ea611d879809afd2e1e0f100e82d0 (atomic ledger/results publication)
**Ledger generation:** 5040 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10473 | 103.386 | 93.318 | +8.65% | -0.49% | 2.25x | 13.4 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CC/USD | 0.08441 | 82.017 | 74.038 | +5.17% | -1.40% | 8.76x | 7.1 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.73089 | 69.797 | 66.824 | +3.75% | +0.58% | 1.01x | 5.6 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05059 | 66.406 | 59.325 | +3.90% | -1.58% | 10.80x | 11.9 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ONDO/USD | 0.15124 | 60.686 | 65.924 | +2.41% | -0.71% | 0.83x | 11.9 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45308.6 | 53.372 | 59.824 | +0.69% | -0.66% | 0.69x | 0.0 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | W/USD | 0.00621 | 44.804 | 34.613 | +1.44% | -0.05% | 2.04x | 12.9 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278848 | 43.494 | 49.418 | +0.51% | -0.20% | 0.51x | 1.3 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DCR/USD | 7.471 | 40.323 | 45.992 | +2.34% | +0.17% | 0.35x | 2.7 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4521 | 39.837 | 49.468 | +2.33% | -0.41% | 0.24x | 6.2 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | LTC/USD | 41.8 | 36.490 | 49.503 | +0.34% | -1.00% | 0.20x | 4.8 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | CAP/USD | 0.096693 | 33.731 | 38.810 | +1.24% | +0.43% | 0.28x | 6.1 | 2026-12-22T16:18:30.491275+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.318 | 0.10473 | -0.49% | 2.25x |
| 2 | CC/USD | 74.038 | 0.08441 | -1.40% | 8.76x |
| 3 | DGAI/USD | 66.824 | 0.73089 | +0.58% | 1.01x |
| 4 | ONDO/USD | 65.924 | 0.15124 | -0.71% | 0.83x |
| 5 | XBT/USD | 59.824 | 45308.6 | -0.66% | 0.69x |
| 6 | STRK/USD | 59.325 | 0.05059 | -1.58% | 10.80x |
| 7 | LTC/USD | 49.503 | 41.8 | -1.00% | 0.20x |
| 8 | PEARL/USD | 49.468 | 1.4521 | -0.41% | 0.24x |
| 9 | TRX/USD | 49.418 | 0.278848 | -0.20% | 0.51x |
| 10 | DCR/USD | 45.992 | 7.471 | +0.17% | 0.35x |
| 11 | CAP/USD | 38.810 | 0.096693 | +0.43% | 0.28x |
| 12 | W/USD | 34.613 | 0.00621 | -0.05% | 2.04x |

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

- Persisted scans: 5040; predictions: 49125; observations: 3044574.
- Matured sampled outcomes across 1/6/24/48h: 143623; gap abstentions: 49045. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51106560526 · **Generation:** 5040 · **Legacy run:** 51106560526
**Main quote time:** 2026-12-22T16:18:39.495288+00:00 · **Legacy report time:** 2026-12-22T16:19:24.245822+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10473 | 103.39 | -0.49% | 2.25x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | CC/USD | 0.08441 | 82.02 | -1.40% | 8.76x | STRONG 71/100 | HIGH 65/100 | Do nothing |
| 3 | DGAI/USD ⭐ | 0.73089 | 69.80 | +0.58% | 1.01x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.05059 | 66.41 | -1.58% | 10.80x | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ONDO/USD | 0.15124 | 60.69 | -0.71% | 0.83x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | XBT/USD | 45308.6 | 53.37 | -0.66% | 0.69x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | W/USD | 0.00621 | 44.80 | -0.05% | 2.04x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |
| 8 | TRX/USD | 0.278848 | 43.49 | -0.20% | 0.51x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DCR/USD | 7.471 | 40.32 | +0.17% | 0.35x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 10 | PEARL/USD | 1.4521 | 39.84 | -0.41% | 0.24x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | LTC/USD | 41.8 | 36.49 | -1.00% | 0.20x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | CAP/USD | 0.096693 | 33.73 | +0.43% | 0.28x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73072 | 76.50 | +0.58% | 1.01x | 42092 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

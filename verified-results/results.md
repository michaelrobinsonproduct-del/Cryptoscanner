# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T08:24:44.711660+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48503533791
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b97322c57d2be6cb767e539abcbca17cccb052d3 (atomic ledger/results publication)
**Ledger generation:** 3652 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.441 | 79.359 | 63.374 | +2.36% | +0.20% | 6.70x | 8.6 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5508 | 56.207 | 63.907 | +2.28% | -0.53% | 0.49x | 1.8 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 797.8 | 55.655 | 53.394 | +0.39% | -1.78% | 2.12x | 8.7 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0897 | 53.331 | 56.616 | +3.22% | -1.65% | 1.50x | 22.3 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | TAO/USD | 152.0903 | 52.279 | 61.484 | +1.31% | -1.06% | 0.61x | 5.4 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | LTC/USD | 36.06 | 42.989 | 53.958 | +0.45% | -0.75% | 0.28x | 8.3 | 2026-12-10T08:24:37.808909+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DOT/USD | 63.907 | 0.5508 | -0.53% | 0.49x |
| 2 | VVV/USD | 63.374 | 25.441 | +0.20% | 6.70x |
| 3 | TAO/USD | 61.484 | 152.0903 | -1.06% | 0.61x |
| 4 | FET/USD | 56.616 | 0.0897 | -1.65% | 1.50x |
| 5 | LTC/USD | 53.958 | 36.06 | -0.75% | 0.28x |
| 6 | ZEC/USD | 53.394 | 797.8 | -1.78% | 2.12x |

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

- Persisted scans: 3652; predictions: 34364; observations: 2212461.
- Matured sampled outcomes across 1/6/24/48h: 96728; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48503533791 · **Generation:** 3652 · **Legacy run:** 48503533791
**Main quote time:** 2026-12-10T08:24:44.711660+00:00 · **Legacy report time:** 2026-12-10T08:25:29.176962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.441 | 79.36 | +0.20% | 6.70x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5508 | 56.21 | -0.53% | 0.49x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZEC/USD | 797.8 | 55.66 | -1.78% | 2.12x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 4 | FET/USD | 0.0897 | 53.33 | -1.65% | 1.50x | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | TAO/USD | 152.0903 | 52.28 | -1.06% | 0.61x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | LTC/USD | 36.06 | 42.99 | -0.75% | 0.28x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5508 | 73.04 | +0.09% | 2.08x | 11043 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

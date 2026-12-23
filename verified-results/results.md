# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T11:46:55.777056+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51323073821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae61ccb0127b2f54dc3b529e16b46b378f3f5302 (atomic ledger/results publication)
**Ledger generation:** 5147 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.1719 | 75.034 | 56.516 | +5.10% | +1.38% | 2.16x | 22.3 | 2026-12-23T11:46:50.041677+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.00717 | 65.656 | 56.846 | +11.51% | -1.24% | 3.01x | 42.1 | 2026-12-23T11:46:50.041677+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.0084 | 65.140 | 63.244 | +5.13% | +0.24% | 1.07x | 23.8 | 2026-12-23T11:46:50.041677+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02268 | 37.879 | 39.163 | +1.75% | +0.94% | 0.40x | 17.7 | 2026-12-23T11:46:50.041677+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15754 | 37.561 | 38.908 | +0.46% | +0.93% | 0.40x | 17.8 | 2026-12-23T11:46:50.041677+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 63.244 | 0.0084 | +0.24% | 1.07x |
| 2 | WLFI/USD | 56.846 | 0.00717 | -1.24% | 3.01x |
| 3 | RIVER/USD | 56.516 | 1.1719 | +1.38% | 2.16x |
| 4 | KAS/USD | 39.163 | 0.02268 | +0.94% | 0.40x |
| 5 | ONDO/USD | 38.908 | 0.15754 | +0.93% | 0.40x |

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

- Persisted scans: 5147; predictions: 49848; observations: 3108599.
- Matured sampled outcomes across 1/6/24/48h: 146620; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1046 (sampled only; not a success-rate estimate).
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

**Writer:** 51323073821 · **Generation:** 5147 · **Legacy run:** 51323073821
**Main quote time:** 2026-12-23T11:46:55.777056+00:00 · **Legacy report time:** 2026-12-23T11:47:56.174122+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.1719 | 75.03 | +1.38% | 2.16x | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 2 | WLFI/USD | 0.00717 | 65.66 | -1.24% | 3.01x | MODERATE 48/100 | EXTREME 92/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.0084 | 65.14 | +0.24% | 1.07x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 4 | KAS/USD | 0.02268 | 37.88 | +0.94% | 0.40x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 5 | ONDO/USD | 0.15754 | 37.56 | +0.93% | 0.40x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.1719 | 76.56 | +1.38% | 2.16x | 2234 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD ⭐ | 0.00844 | 76.55 | +0.24% | 1.07x | 6054 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** RIVER/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

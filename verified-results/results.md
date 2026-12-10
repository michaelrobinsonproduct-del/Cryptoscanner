# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T20:24:19.122891+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48638599327
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ba4ed46f9e5f99b401a6f3db7a71f45f0ff9fe7 (atomic ledger/results publication)
**Ledger generation:** 3716 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05213 | 95.261 | 72.118 | +7.18% | +1.63% | 3.20x | 11.5 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | STRONG 98/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | FET/USD | 0.0894 | 66.052 | 51.052 | +2.88% | +0.00% | 4.84x | 22.4 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09776 | 62.995 | 72.075 | +3.92% | -1.67% | 0.93x | 11.3 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 4 | GRASS/USD | 0.3 | 62.455 | 68.470 | +5.93% | -1.35% | 1.07x | 16.7 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | LTC/USD | 36.18 | 51.635 | 57.695 | +0.78% | +0.11% | 0.34x | 5.5 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MORPHO/USD | 1.30429 | 47.793 | 38.120 | +1.69% | +0.07% | 1.93x | 10.4 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.462 | 36.980 | 36.666 | +1.63% | +0.08% | 0.99x | 14.4 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5401 | 26.935 | 35.916 | +0.30% | -0.31% | 0.26x | 7.4 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00055101 | 15.205 | 20.985 | +1.07% | +0.01% | 0.42x | 35.9 | 2026-12-10T20:24:11.194654+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 72.118 | 0.05213 | +1.63% | 3.20x |
| 2 | ALGO/USD | 72.075 | 0.09776 | -1.67% | 0.93x |
| 3 | GRASS/USD | 68.470 | 0.3 | -1.35% | 1.07x |
| 4 | LTC/USD | 57.695 | 36.18 | +0.11% | 0.34x |
| 5 | FET/USD | 51.052 | 0.0894 | +0.00% | 4.84x |
| 6 | MORPHO/USD | 38.120 | 1.30429 | +0.07% | 1.93x |
| 7 | PEARL/USD | 36.666 | 1.462 | +0.08% | 0.99x |
| 8 | DOT/USD | 35.916 | 0.5401 | -0.31% | 0.26x |
| 9 | AKE/USD | 20.985 | 0.00055101 | +0.01% | 0.42x |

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

- Persisted scans: 3716; predictions: 34963; observations: 2250137.
- Matured sampled outcomes across 1/6/24/48h: 98814; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48638599327 · **Generation:** 3716 · **Legacy run:** 48638599327
**Main quote time:** 2026-12-10T20:24:19.122891+00:00 · **Legacy report time:** 2026-12-10T20:24:53.553713+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05213 | 95.26 | +1.63% | 3.20x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | FET/USD | 0.0894 | 66.05 | +0.00% | 4.84x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.09776 | 62.99 | -1.67% | 0.93x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 4 | GRASS/USD | 0.3 | 62.45 | -1.35% | 1.07x | WEAK 36/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | LTC/USD | 36.18 | 51.64 | +0.11% | 0.34x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | MORPHO/USD ⭐ | 1.30429 | 47.79 | +0.07% | 1.93x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 7 | PEARL/USD | 1.462 | 36.98 | +0.08% | 0.99x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | DOT/USD | 0.5401 | 26.94 | -0.31% | 0.26x | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AKE/USD | 0.00055101 | 15.21 | +0.01% | 0.42x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05226 | 95.78 | +1.63% | 3.20x | 7011 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | MORPHO/USD ⭐ | 1.3039 | 46.73 | +0.07% | 1.93x | 3298 | MODERATE 68/100 | HIGH 67/100 | Watch |

**Same-run overlap:** APE/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

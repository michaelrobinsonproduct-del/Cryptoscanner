# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T06:14:12.580553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49732385636
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73efebcdc87e7e5256ecec62f501a3a4017df50a (atomic ledger/results publication)
**Ledger generation:** 4346 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.24 | 79.205 | 80.729 | +4.01% | -0.35% | 1.02x | 4.7 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TAO/USD | 151.6038 | 78.631 | 86.406 | +4.98% | -0.05% | 0.25x | 6.9 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XMR/USD | 360.86 | 74.520 | 71.487 | +3.31% | +0.41% | 1.10x | 13.3 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 629.1 | 67.087 | 66.740 | +1.96% | +0.19% | 0.94x | 4.0 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1403.32 | 63.422 | 67.227 | +1.75% | -0.21% | 0.72x | 0.1 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 55.63 | 60.544 | 64.444 | +1.48% | -0.34% | 0.78x | 1.8 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.2 | 59.492 | 67.413 | +1.89% | -0.21% | 0.31x | 1.6 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 44713.4 | 58.957 | 62.500 | +1.07% | -0.20% | 0.75x | 0.0 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.6346 | 57.710 | 49.873 | +1.86% | +0.52% | 1.52x | 0.6 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1495 | 56.712 | 63.103 | +8.89% | -0.86% | 0.79x | 26.8 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | BNB/USD | 433.78 | 56.343 | 57.568 | +0.85% | -0.04% | 0.90x | 1.6 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ALGO/USD | 0.09967 | 54.227 | 54.733 | +0.46% | +0.65% | 0.63x | 7.0 | 2026-12-16T06:14:06.833169+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.406 | 151.6038 | -0.05% | 0.25x |
| 2 | LTC/USD | 80.729 | 42.24 | -0.35% | 1.02x |
| 3 | XMR/USD | 71.487 | 360.86 | +0.41% | 1.10x |
| 4 | HYPE/USD | 67.413 | 63.2 | -0.21% | 0.31x |
| 5 | ETH/USD | 67.227 | 1403.32 | -0.21% | 0.72x |
| 6 | ZEC/USD | 66.740 | 629.1 | +0.19% | 0.94x |
| 7 | SOL/USD | 64.444 | 55.63 | -0.34% | 0.78x |
| 8 | PONS/USD | 63.103 | 0.1495 | -0.86% | 0.79x |
| 9 | XBT/USD | 62.500 | 44713.4 | -0.20% | 0.75x |
| 10 | BNB/USD | 57.568 | 433.78 | -0.04% | 0.90x |
| 11 | ALGO/USD | 54.733 | 0.09967 | +0.65% | 0.63x |
| 12 | PEARL/USD | 49.873 | 1.6346 | +0.52% | 1.52x |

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

- Persisted scans: 4346; predictions: 42046; observations: 2627664.
- Matured sampled outcomes across 1/6/24/48h: 123791; gap abstentions: 39265. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49732385636 · **Generation:** 4346 · **Legacy run:** 49732385636
**Main quote time:** 2026-12-16T06:14:12.580553+00:00 · **Legacy report time:** 2026-12-16T06:14:38.690725+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 42.24 | 79.21 | -0.35% | 1.02x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | TAO/USD | 151.6038 | 78.63 | -0.05% | 0.25x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | XMR/USD ⭐ | 360.86 | 74.52 | +0.41% | 1.10x | STRONG 77/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 629.1 | 67.09 | +0.19% | 0.94x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1403.32 | 63.42 | -0.21% | 0.72x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 55.63 | 60.54 | -0.34% | 0.78x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 63.2 | 59.49 | -0.21% | 0.31x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 44713.4 | 58.96 | -0.20% | 0.75x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.6346 | 57.71 | +0.52% | 1.52x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | PONS/USD | 0.1495 | 56.71 | -0.86% | 0.79x | WEAK 23/100 | EXTREME 92/100 | Do nothing |
| 11 | BNB/USD | 433.78 | 56.34 | -0.04% | 0.90x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | ALGO/USD | 0.09967 | 54.23 | +0.65% | 0.63x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 360.43 | 76.83 | +0.41% | 1.10x | 10349 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

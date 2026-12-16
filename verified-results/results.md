# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T23:26:07.610522+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49930292927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dba56f95500e13bf53d97cb727406e779995c7c6 (atomic ledger/results publication)
**Ledger generation:** 4433 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.101 | 91.138 | 73.656 | +4.77% | +0.50% | 4.00x | 9.9 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.515 | 85.816 | 89.267 | +6.50% | -0.38% | 0.84x | 7.8 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 645.38 | 83.059 | 85.803 | +4.60% | +0.45% | 0.50x | 2.8 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | AKT/USD | 0.3678 | 81.894 | 65.667 | +5.36% | +0.25% | 2.56x | 8.2 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | STRONG 96/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | TAO/USD | 150.1782 | 75.315 | 79.028 | +3.99% | -0.03% | 0.64x | 7.9 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.622e-06 | 75.251 | 76.773 | +4.77% | +0.64% | 0.53x | 2.8 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.06212 | 74.610 | 79.977 | +6.81% | -4.07% | 8.74x | 8.1 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 62.81 | 74.065 | 62.211 | +1.26% | -0.36% | 2.37x | 3.2 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.298 | 62.525 | 70.283 | +6.78% | -0.13% | 0.29x | 17.5 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | RIVER/USD | 0.8735 | 61.452 | 66.364 | +5.75% | -0.30% | 0.66x | 12.6 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.67 | 58.517 | 61.544 | +3.28% | +0.04% | 0.68x | 3.5 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | WLD/USD | 0.191 | 51.848 | 49.302 | +2.58% | +0.32% | 1.10x | 5.2 | 2026-12-16T23:26:00.403941+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.267 | 24.515 | -0.38% | 0.84x |
| 2 | ZEC/USD | 85.803 | 645.38 | +0.45% | 0.50x |
| 3 | FARTCOIN/USD | 79.977 | 0.06212 | -4.07% | 8.74x |
| 4 | TAO/USD | 79.028 | 150.1782 | -0.03% | 0.64x |
| 5 | PEPE/USD | 76.773 | 3.622e-06 | +0.64% | 0.53x |
| 6 | ENA/USD | 73.656 | 0.101 | +0.50% | 4.00x |
| 7 | LIGHTER/USD | 70.283 | 2.298 | -0.13% | 0.29x |
| 8 | RIVER/USD | 66.364 | 0.8735 | -0.30% | 0.66x |
| 9 | AKT/USD | 65.667 | 0.3678 | +0.25% | 2.56x |
| 10 | HYPE/USD | 62.211 | 62.81 | -0.36% | 2.37x |
| 11 | AVAX/USD | 61.544 | 5.67 | +0.04% | 0.68x |
| 12 | WLD/USD | 49.302 | 0.191 | +0.32% | 1.10x |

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

- Persisted scans: 4433; predictions: 43077; observations: 2679886.
- Matured sampled outcomes across 1/6/24/48h: 126855; gap abstentions: 40452. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49930292927 · **Generation:** 4433 · **Legacy run:** 49930292927
**Main quote time:** 2026-12-16T23:26:07.610522+00:00 · **Legacy report time:** 2026-12-16T23:26:45.526028+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.101 | 91.14 | +0.50% | 4.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 24.515 | 85.82 | -0.38% | 0.84x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 645.38 | 83.06 | +0.45% | 0.50x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 4 | AKT/USD ⭐ | 0.3678 | 81.89 | +0.25% | 2.56x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | TAO/USD | 150.1782 | 75.31 | -0.03% | 0.64x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEPE/USD | 3.622e-06 | 75.25 | +0.64% | 0.53x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | FARTCOIN/USD | 0.06212 | 74.61 | -4.07% | 8.74x | MODERATE 67/100 | HIGH 65/100 | Do nothing |
| 8 | HYPE/USD | 62.81 | 74.06 | -0.36% | 2.37x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | LIGHTER/USD | 2.298 | 62.53 | -0.13% | 0.29x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 10 | RIVER/USD | 0.8735 | 61.45 | -0.30% | 0.66x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 11 | AVAX/USD | 5.67 | 58.52 | +0.04% | 0.68x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | WLD/USD | 0.191 | 51.85 | +0.32% | 1.10x | MODERATE 61/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1012 | 88.64 | +0.50% | 4.00x | 5253 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | AKT/USD ⭐ | 0.3678 | 82.45 | +0.25% | 2.56x | 3088 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ENA/USD, AKT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

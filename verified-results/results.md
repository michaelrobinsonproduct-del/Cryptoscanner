# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T02:26:52.397138+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53074970248
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4211eeeae70f424fff01189224a335f1d76b6d1 (atomic ledger/results publication)
**Ledger generation:** 6108 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.00633 | 86.831 | 66.118 | +5.84% | +1.46% | 2.34x | 11.1 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TAO/USD | 153.6538 | 65.379 | 49.160 | +0.76% | +0.24% | 3.09x | 22.3 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SHX/USD | 0.00265 | 48.505 | 31.421 | +0.57% | +0.42% | 3.53x | 7.5 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.13786 | 48.186 | 50.025 | +2.62% | +0.02% | 0.81x | 11.6 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | MON/USD | 0.0087 | 47.088 | 28.620 | +0.46% | +0.69% | 3.35x | 23.0 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2311 | 45.761 | 50.146 | +2.44% | -0.17% | 0.65x | 8.7 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TIA/USD | 0.247 | 43.894 | 40.242 | +1.86% | +0.20% | 1.26x | 8.1 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XMR/USD | 397.32 | 42.633 | 45.700 | +0.43% | +0.12% | 0.63x | 8.3 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4109 | 37.255 | 39.031 | +0.78% | +0.07% | 0.79x | 4.3 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 10 | SHIB/USD | 2.976e-06 | 36.175 | 37.320 | +0.61% | +0.07% | 0.85x | 3.4 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 11 | SEI/USD | 0.03004 | 35.098 | 38.286 | +1.66% | +0.03% | 0.66x | 10.0 | 2027-01-01T02:26:44.014746+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 66.118 | 0.00633 | +1.46% | 2.34x |
| 2 | WLD/USD | 50.146 | 0.2311 | -0.17% | 0.65x |
| 3 | ONDO/USD | 50.025 | 0.13786 | +0.02% | 0.81x |
| 4 | TAO/USD | 49.160 | 153.6538 | +0.24% | 3.09x |
| 5 | XMR/USD | 45.700 | 397.32 | +0.12% | 0.63x |
| 6 | TIA/USD | 40.242 | 0.247 | +0.20% | 1.26x |
| 7 | PEARL/USD | 39.031 | 1.4109 | +0.07% | 0.79x |
| 8 | SEI/USD | 38.286 | 0.03004 | +0.03% | 0.66x |
| 9 | SHIB/USD | 37.320 | 2.976e-06 | +0.07% | 0.85x |
| 10 | SHX/USD | 31.421 | 0.00265 | +0.42% | 3.53x |
| 11 | MON/USD | 28.620 | 0.0087 | +0.69% | 3.35x |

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

- Persisted scans: 6108; predictions: 59201; observations: 3688891.
- Matured sampled outcomes across 1/6/24/48h: 183331; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1352 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53074970248 · **Generation:** 6108 · **Legacy run:** 53074970248
**Main quote time:** 2027-01-01T02:26:52.397138+00:00 · **Legacy report time:** 2027-01-01T02:27:37.025287+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.00633 | 86.83 | +1.46% | 2.34x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | TAO/USD ⭐ | 153.6538 | 65.38 | +0.24% | 3.09x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | SHX/USD | 0.00265 | 48.51 | +0.42% | 3.53x | STRONG 79/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD | 0.13786 | 48.19 | +0.02% | 0.81x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | MON/USD | 0.0087 | 47.09 | +0.69% | 3.35x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 6 | WLD/USD | 0.2311 | 45.76 | -0.17% | 0.65x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TIA/USD ⭐ | 0.247 | 43.89 | +0.20% | 1.26x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 8 | XMR/USD | 397.32 | 42.63 | +0.12% | 0.63x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD | 1.4109 | 37.26 | +0.07% | 0.79x | WEAK 39/100 | HIGH 67/100 | Watch |
| 10 | SHIB/USD | 2.976e-06 | 36.17 | +0.07% | 0.85x | WEAK 38/100 | HIGH 67/100 | Watch |
| 11 | SEI/USD | 0.03004 | 35.10 | +0.03% | 0.66x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006336 | 80.23 | +1.46% | 2.34x | 3298 | STRONG 95/100 | VERY_HIGH 79/100 | Watch |
| 2 | TAO/USD ⭐ | 153.6289 | 54.61 | +0.24% | 3.09x | 21987 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD | 70.06 | 54.25 | +0.52% | 1.55x | 16310 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | TIA/USD ⭐ | 0.247 | 46.71 | +0.20% | 1.26x | 2684 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 5 | DOT/USD | 0.5226 | 39.94 | +0.23% | 1.49x | 8662 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DRIFT/USD, TAO/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

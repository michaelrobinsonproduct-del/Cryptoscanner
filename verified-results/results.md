# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T07:01:54.120035+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51530846492
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcbcf2167fb77cf59489e939c51155cc72ffe422 (atomic ledger/results publication)
**Ledger generation:** 5248 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47604.3 | 77.161 | 63.920 | +1.28% | -0.35% | 2.95x | 0.0 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1539.86 | 75.155 | 61.997 | +1.00% | -0.37% | 4.18x | 0.1 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 169.8523 | 71.534 | 56.657 | +0.64% | -0.02% | 3.11x | 5.7 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2191 | 67.484 | 53.048 | +0.27% | -0.11% | 7.70x | 7.2 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 32.789 | 63.886 | 52.294 | +1.20% | +0.55% | 1.88x | 13.1 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78633 | 60.364 | 65.840 | +1.56% | -0.29% | 0.60x | 0.1 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 59.5 | 59.178 | 58.183 | +0.57% | -0.07% | 1.13x | 1.7 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 69.17 | 57.971 | 64.963 | +1.53% | +0.12% | 0.24x | 1.4 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 722.23 | 55.625 | 63.874 | +1.48% | -0.17% | 0.26x | 2.9 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.08184 | 53.764 | 57.798 | +3.59% | -0.29% | 0.74x | 6.1 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | PAXG/USD | 3628.26 | 53.155 | 41.779 | +0.98% | -0.02% | 2.15x | 1.4 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03697 | 52.937 | 49.284 | +1.45% | -0.05% | 1.39x | 2.7 | 2026-12-24T07:01:44.594582+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 65.840 | 0.78633 | -0.29% | 0.60x |
| 2 | HYPE/USD | 64.963 | 69.17 | +0.12% | 0.24x |
| 3 | XBT/USD | 63.920 | 47604.3 | -0.35% | 2.95x |
| 4 | ZEC/USD | 63.874 | 722.23 | -0.17% | 0.26x |
| 5 | ETH/USD | 61.997 | 1539.86 | -0.37% | 4.18x |
| 6 | SOL/USD | 58.183 | 59.5 | -0.07% | 1.13x |
| 7 | CC/USD | 57.798 | 0.08184 | -0.29% | 0.74x |
| 8 | TAO/USD | 56.657 | 169.8523 | -0.02% | 3.11x |
| 9 | NEAR/USD | 53.048 | 2.2191 | -0.11% | 7.70x |
| 10 | VVV/USD | 52.294 | 32.789 | +0.55% | 1.88x |
| 11 | NIGHT/USD | 49.284 | 0.03697 | -0.05% | 1.39x |
| 12 | PAXG/USD | 41.779 | 3628.26 | -0.02% | 2.15x |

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

- Persisted scans: 5248; predictions: 50718; observations: 3169357.
- Matured sampled outcomes across 1/6/24/48h: 149718; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51530846492 · **Generation:** 5248 · **Legacy run:** 51530846492
**Main quote time:** 2026-12-24T07:01:54.120035+00:00 · **Legacy report time:** 2026-12-24T07:02:38.609729+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47604.3 | 77.16 | -0.35% | 2.95x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1539.86 | 75.16 | -0.37% | 4.18x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD | 169.8523 | 71.53 | -0.02% | 3.11x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.2191 | 67.48 | -0.11% | 7.70x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD ⭐ | 32.789 | 63.89 | +0.55% | 1.88x | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 6 | XRP/USD | 0.78633 | 60.36 | -0.29% | 0.60x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 59.5 | 59.18 | -0.07% | 1.13x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 69.17 | 57.97 | +0.12% | 0.24x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 722.23 | 55.63 | -0.17% | 0.26x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.08184 | 53.76 | -0.29% | 0.74x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | PAXG/USD | 3628.26 | 53.15 | -0.02% | 2.15x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 12 | NIGHT/USD | 0.03697 | 52.94 | -0.05% | 1.39x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.935 | 59.34 | +0.55% | 1.88x | 8481 | STRONG 80/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T03:21:33.382656+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51888958868
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f71d9813b0c79d9b303458d3d4ccab994e173090 (atomic ledger/results publication)
**Ledger generation:** 5436 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 175.7798 | 73.760 | 56.716 | +1.18% | +0.41% | 3.60x | 8.4 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FIGHT/USD | 0.02295 | 63.908 | 45.617 | +3.47% | +0.66% | 2.88x | 21.9 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106057 | 58.981 | 46.071 | +1.22% | -0.42% | 4.50x | 1.7 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2654 | 53.898 | 45.870 | +0.38% | -0.24% | 1.92x | 4.9 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 32.549 | 50.490 | 35.721 | +0.32% | -0.05% | 3.12x | 9.2 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CRV/USD | 0.1391 | 44.549 | 31.447 | +0.56% | -0.38% | 6.73x | 11.5 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | CC/USD | 0.08918 | 40.977 | 43.993 | +0.53% | -1.15% | 1.27x | 1.1 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | WEAK 30/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | STRK/USD | 0.06267 | 36.514 | 37.661 | +0.27% | +1.33% | 0.22x | 12.8 | 2026-12-26T03:21:29.215339+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 56.716 | 175.7798 | +0.41% | 3.60x |
| 2 | CAP/USD | 46.071 | 0.106057 | -0.42% | 4.50x |
| 3 | NEAR/USD | 45.870 | 2.2654 | -0.24% | 1.92x |
| 4 | FIGHT/USD | 45.617 | 0.02295 | +0.66% | 2.88x |
| 5 | CC/USD | 43.993 | 0.08918 | -1.15% | 1.27x |
| 6 | STRK/USD | 37.661 | 0.06267 | +1.33% | 0.22x |
| 7 | VVV/USD | 35.721 | 32.549 | -0.05% | 3.12x |
| 8 | CRV/USD | 31.447 | 0.1391 | -0.38% | 6.73x |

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

- Persisted scans: 5436; predictions: 52864; observations: 3282718.
- Matured sampled outcomes across 1/6/24/48h: 158138; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51888958868 · **Generation:** 5436 · **Legacy run:** 51888958868
**Main quote time:** 2026-12-26T03:21:33.382656+00:00 · **Legacy report time:** 2026-12-26T03:22:05.110978+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 175.7798 | 73.76 | +0.41% | 3.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD ⭐ | 0.02295 | 63.91 | +0.66% | 2.88x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 3 | CAP/USD | 0.106057 | 58.98 | -0.42% | 4.50x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.2654 | 53.90 | -0.24% | 1.92x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 32.549 | 50.49 | -0.05% | 3.12x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | CRV/USD | 0.1391 | 44.55 | -0.38% | 6.73x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 7 | CC/USD | 0.08918 | 40.98 | -1.15% | 1.27x | WEAK 30/100 | HIGH 65/100 | Do nothing |
| 8 | STRK/USD | 0.06267 | 36.51 | +1.33% | 0.22x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02295 | 69.49 | +0.66% | 2.88x | 2037 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 175.7217 | 58.59 | +0.41% | 3.60x | 8651 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

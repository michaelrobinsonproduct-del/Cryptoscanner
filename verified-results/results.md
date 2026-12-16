# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T01:54:16.102823+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49696119413
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cd9107847f49c8bfc0c60f55ce0ed8a89e4c9b8 (atomic ledger/results publication)
**Ledger generation:** 4321 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 41.11 | 71.662 | 61.189 | +1.23% | +0.78% | 1.66x | 4.9 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 44531.9 | 67.115 | 59.628 | +0.66% | -0.16% | 1.83x | 0.0 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1387.11 | 67.087 | 58.999 | +0.58% | -0.22% | 1.92x | 0.1 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 55.09 | 64.740 | 57.540 | +0.49% | -0.15% | 1.79x | 1.8 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZRX/USD | 0.06666 | 62.364 | 63.395 | +6.96% | -0.80% | 1.30x | 25.6 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | WEAK 31/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | LINK/USD | 6.94138 | 59.522 | 53.184 | +0.27% | -0.31% | 1.79x | 5.0 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 619.56 | 58.782 | 55.488 | +0.41% | -0.46% | 1.56x | 4.8 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5343 | 58.650 | 60.676 | +0.94% | -0.06% | 0.83x | 1.9 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | IMX/USD | 0.07367 | 57.073 | 59.847 | +8.58% | +0.42% | 0.51x | 32.8 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.549 | 50.108 | 44.584 | +1.07% | -0.16% | 1.63x | 5.4 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0442636 | 49.551 | 47.370 | +0.41% | -0.50% | 1.47x | 0.2 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.352 | 48.602 | 59.183 | +0.90% | -0.53% | 0.21x | 4.2 | 2026-12-16T01:54:09.652567+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZRX/USD | 63.395 | 0.06666 | -0.80% | 1.30x |
| 2 | LTC/USD | 61.189 | 41.11 | +0.78% | 1.66x |
| 3 | SUI/USD | 60.676 | 0.5343 | -0.06% | 0.83x |
| 4 | IMX/USD | 59.847 | 0.07367 | +0.42% | 0.51x |
| 5 | XBT/USD | 59.628 | 44531.9 | -0.16% | 1.83x |
| 6 | NEAR/USD | 59.183 | 2.352 | -0.53% | 0.21x |
| 7 | ETH/USD | 58.999 | 1387.11 | -0.22% | 1.92x |
| 8 | SOL/USD | 57.540 | 55.09 | -0.15% | 1.79x |
| 9 | ZEC/USD | 55.488 | 619.56 | -0.46% | 1.56x |
| 10 | LINK/USD | 53.184 | 6.94138 | -0.31% | 1.79x |
| 11 | XDG/USD | 47.370 | 0.0442636 | -0.50% | 1.47x |
| 12 | AVAX/USD | 44.584 | 5.549 | -0.16% | 1.63x |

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

- Persisted scans: 4321; predictions: 41746; observations: 2612743.
- Matured sampled outcomes across 1/6/24/48h: 123221; gap abstentions: 38789. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49696119413 · **Generation:** 4321 · **Legacy run:** 49696119413
**Main quote time:** 2026-12-16T01:54:16.102823+00:00 · **Legacy report time:** 2026-12-16T01:54:49.416069+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.11 | 71.66 | +0.78% | 1.66x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 44531.9 | 67.12 | -0.16% | 1.83x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1387.11 | 67.09 | -0.22% | 1.92x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 55.09 | 64.74 | -0.15% | 1.79x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | ZRX/USD | 0.06666 | 62.36 | -0.80% | 1.30x | WEAK 31/100 | EXTREME 85/100 | Do nothing |
| 6 | LINK/USD | 6.94138 | 59.52 | -0.31% | 1.79x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 619.56 | 58.78 | -0.46% | 1.56x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5343 | 58.65 | -0.06% | 0.83x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | IMX/USD | 0.07367 | 57.07 | +0.42% | 0.51x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 10 | AVAX/USD | 5.549 | 50.11 | -0.16% | 1.63x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0442636 | 49.55 | -0.50% | 1.47x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | NEAR/USD | 2.352 | 48.60 | -0.53% | 0.21x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.17 | 68.66 | +0.78% | 1.66x | 17968 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

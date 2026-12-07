# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:54:08.084107+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47895184950
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e6e9dd27d663135086d67ebf7ab354a77cf08719 (atomic ledger/results publication)
**Ledger generation:** 3426 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 318.88 | 91.867 | 94.652 | +6.92% | -0.79% | 1.12x | 10.7 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8399 | 87.465 | 71.693 | +10.58% | +1.41% | 1.87x | 21.6 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | XPL/USD | 0.02558 | 84.880 | 73.873 | +9.22% | -0.43% | 2.31x | 11.7 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79044 | 79.793 | 73.950 | +2.76% | -0.63% | 1.90x | 0.8 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 24.764 | 74.553 | 85.126 | +5.53% | -1.06% | 0.47x | 8.9 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | XBT/USD | 47680 | 69.128 | 73.513 | +2.79% | -0.53% | 0.83x | 2.0 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.63e-06 | 68.312 | 76.393 | +3.45% | -0.52% | 0.45x | 5.5 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1459.95 | 65.366 | 69.277 | +2.04% | -0.27% | 0.75x | 0.1 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12233 | 64.908 | 64.193 | +2.23% | -0.99% | 1.57x | 4.3 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 34.79 | 62.346 | 54.344 | +0.32% | -0.71% | 2.16x | 5.8 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.266149 | 61.941 | 60.474 | +0.89% | -0.05% | 1.17x | 1.5 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | BCH/USD | 186.75 | 53.812 | 64.391 | +3.53% | -0.32% | 0.10x | 5.4 | 2026-12-07T18:53:59.589391+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.652 | 318.88 | -0.79% | 1.12x |
| 2 | VVV/USD | 85.126 | 24.764 | -1.06% | 0.47x |
| 3 | PEPE/USD | 76.393 | 3.63e-06 | -0.52% | 0.45x |
| 4 | XRP/USD | 73.950 | 0.79044 | -0.63% | 1.90x |
| 5 | XPL/USD | 73.873 | 0.02558 | -0.43% | 2.31x |
| 6 | XBT/USD | 73.513 | 47680 | -0.53% | 0.83x |
| 7 | PIEVERSE/USD | 71.693 | 3.8399 | +1.41% | 1.87x |
| 8 | ETH/USD | 69.277 | 1459.95 | -0.27% | 0.75x |
| 9 | BCH/USD | 64.391 | 186.75 | -0.32% | 0.10x |
| 10 | XLM/USD | 64.193 | 0.12233 | -0.99% | 1.57x |
| 11 | TRX/USD | 60.474 | 0.266149 | -0.05% | 1.17x |
| 12 | LTC/USD | 54.344 | 34.79 | -0.71% | 2.16x |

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

- Persisted scans: 3426; predictions: 32036; observations: 2077832.
- Matured sampled outcomes across 1/6/24/48h: 91471; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47895184950 · **Generation:** 3426 · **Legacy run:** 47895184950
**Main quote time:** 2026-12-07T18:54:08.084107+00:00 · **Legacy report time:** 2026-12-07T18:54:49.516150+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 318.88 | 91.87 | -0.79% | 1.12x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8399 | 87.47 | +1.41% | 1.87x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | XPL/USD | 0.02558 | 84.88 | -0.43% | 2.31x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 4 | XRP/USD | 0.79044 | 79.79 | -0.63% | 1.90x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 24.764 | 74.55 | -1.06% | 0.47x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 6 | XBT/USD | 47680 | 69.13 | -0.53% | 0.83x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | PEPE/USD | 3.63e-06 | 68.31 | -0.52% | 0.45x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1459.95 | 65.37 | -0.27% | 0.75x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.12233 | 64.91 | -0.99% | 1.57x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 34.79 | 62.35 | -0.71% | 2.16x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.266149 | 61.94 | -0.05% | 1.17x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | BCH/USD | 186.75 | 53.81 | -0.32% | 0.10x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8399 | 82.22 | +1.41% | 1.87x | 3611 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

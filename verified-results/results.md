# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:33:55.072420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47867101152
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5a3601c84f8e9fd41ba8631ed147bc7bf013b490 (atomic ledger/results publication)
**Ledger generation:** 3412 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XPL/USD | 0.02515 | 79.653 | 73.807 | +7.39% | -1.03% | 2.10x | 11.9 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 24.58 | 77.338 | 76.818 | +4.75% | +0.35% | 0.88x | 14.3 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 47513.9 | 66.261 | 69.972 | +2.43% | -0.87% | 1.06x | 4.1 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CT/USD | 0.1438 | 65.444 | 68.762 | +6.60% | +0.42% | 0.46x | 13.9 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.78983 | 63.220 | 73.711 | +2.68% | -0.91% | 0.41x | 0.1 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LTC/USD | 34.84 | 62.662 | 55.357 | +0.46% | -0.83% | 2.14x | 5.7 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.625e-06 | 61.583 | 75.378 | +3.31% | -1.28% | 0.26x | 5.5 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.265194 | 59.803 | 57.673 | +0.52% | -0.17% | 1.30x | 2.0 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 308.97 | 57.741 | 71.470 | +3.60% | -1.47% | 0.36x | 17.5 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.122407 | 56.587 | 61.355 | +2.30% | -0.13% | 0.59x | 7.5 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1457.75 | 54.628 | 66.210 | +1.89% | -0.83% | 0.26x | 4.0 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.04601 | 50.517 | 51.154 | +1.39% | -0.37% | 1.12x | 2.2 | 2026-12-07T16:33:46.620129+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.818 | 24.58 | +0.35% | 0.88x |
| 2 | PEPE/USD | 75.378 | 3.625e-06 | -1.28% | 0.26x |
| 3 | XPL/USD | 73.807 | 0.02515 | -1.03% | 2.10x |
| 4 | XRP/USD | 73.711 | 0.78983 | -0.91% | 0.41x |
| 5 | XMR/USD | 71.470 | 308.97 | -1.47% | 0.36x |
| 6 | XBT/USD | 69.972 | 47513.9 | -0.87% | 1.06x |
| 7 | CT/USD | 68.762 | 0.1438 | +0.42% | 0.46x |
| 8 | ETH/USD | 66.210 | 1457.75 | -0.83% | 0.26x |
| 9 | XLM/USD | 61.355 | 0.122407 | -0.13% | 0.59x |
| 10 | TRX/USD | 57.673 | 0.265194 | -0.17% | 1.30x |
| 11 | LTC/USD | 55.357 | 34.84 | -0.83% | 2.14x |
| 12 | NIGHT/USD | 51.154 | 0.04601 | -0.37% | 1.12x |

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

- Persisted scans: 3412; predictions: 31868; observations: 2069460.
- Matured sampled outcomes across 1/6/24/48h: 90829; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47867101152 · **Generation:** 3412 · **Legacy run:** 47867101152
**Main quote time:** 2026-12-07T16:33:55.072420+00:00 · **Legacy report time:** 2026-12-07T16:34:37.490678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD | 0.02515 | 79.65 | -1.03% | 2.10x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 24.58 | 77.34 | +0.35% | 0.88x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 47513.9 | 66.26 | -0.87% | 1.06x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | CT/USD | 0.1438 | 65.44 | +0.42% | 0.46x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 5 | XRP/USD | 0.78983 | 63.22 | -0.91% | 0.41x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | LTC/USD | 34.84 | 62.66 | -0.83% | 2.14x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.625e-06 | 61.58 | -1.28% | 0.26x | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | TRX/USD | 0.265194 | 59.80 | -0.17% | 1.30x | WEAK 40/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 308.97 | 57.74 | -1.47% | 0.36x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 10 | XLM/USD | 0.122407 | 56.59 | -0.13% | 0.59x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1457.75 | 54.63 | -0.83% | 0.26x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NIGHT/USD | 0.04601 | 50.52 | -0.37% | 1.12x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

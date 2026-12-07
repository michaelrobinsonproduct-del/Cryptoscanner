# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:03:30.770856+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47836624372
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 76c8d93fb0056b4fbe2218c4851c5e11d280c6c5 (atomic ledger/results publication)
**Ledger generation:** 3397 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315.29 | 95.540 | 88.212 | +5.72% | +0.14% | 1.66x | 13.7 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1458.17 | 75.247 | 68.406 | +1.92% | -0.11% | 1.74x | 0.1 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BCH/USD | 185.03 | 69.829 | 54.340 | +2.57% | +0.10% | 9.58x | 8.1 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.12291 | 62.606 | 67.315 | +2.72% | -0.13% | 0.59x | 4.2 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XRP/USD | 0.7842 | 61.348 | 68.459 | +1.95% | -0.50% | 0.54x | 0.4 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.599e-06 | 61.214 | 70.176 | +2.56% | -0.30% | 0.26x | 5.6 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ADA/USD | 0.129685 | 53.272 | 58.161 | +0.62% | -0.01% | 0.52x | 2.3 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XBT/USD | 46696.9 | 52.446 | 59.684 | +0.67% | -0.23% | 0.39x | 0.0 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.265498 | 52.264 | 58.293 | +0.64% | -0.03% | 0.41x | 1.6 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00753 | 41.087 | 35.289 | +1.21% | +0.54% | 1.31x | 13.3 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02369 | 34.370 | 36.121 | +1.15% | +0.17% | 0.74x | 12.7 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | DCR/USD | 9.514 | 31.021 | 38.562 | +1.25% | -0.07% | 0.28x | 2.1 | 2026-12-07T14:03:22.060437+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 88.212 | 315.29 | +0.14% | 1.66x |
| 2 | PEPE/USD | 70.176 | 3.599e-06 | -0.30% | 0.26x |
| 3 | XRP/USD | 68.459 | 0.7842 | -0.50% | 0.54x |
| 4 | ETH/USD | 68.406 | 1458.17 | -0.11% | 1.74x |
| 5 | XLM/USD | 67.315 | 0.12291 | -0.13% | 0.59x |
| 6 | XBT/USD | 59.684 | 46696.9 | -0.23% | 0.39x |
| 7 | TRX/USD | 58.293 | 0.265498 | -0.03% | 0.41x |
| 8 | ADA/USD | 58.161 | 0.129685 | -0.01% | 0.52x |
| 9 | BCH/USD | 54.340 | 185.03 | +0.10% | 9.58x |
| 10 | DCR/USD | 38.562 | 9.514 | -0.07% | 0.28x |
| 11 | XPL/USD | 36.121 | 0.02369 | +0.17% | 0.74x |
| 12 | MON/USD | 35.289 | 0.00753 | +0.54% | 1.31x |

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

- Persisted scans: 3397; predictions: 31688; observations: 2060440.
- Matured sampled outcomes across 1/6/24/48h: 90161; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47836624372 · **Generation:** 3397 · **Legacy run:** 47836624372
**Main quote time:** 2026-12-07T14:03:30.770856+00:00 · **Legacy report time:** 2026-12-07T14:03:59.421040+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 315.29 | 95.54 | +0.14% | 1.66x | STRONG 88/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1458.17 | 75.25 | -0.11% | 1.74x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | BCH/USD ⭐ | 185.03 | 69.83 | +0.10% | 9.58x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.12291 | 62.61 | -0.13% | 0.59x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | XRP/USD | 0.7842 | 61.35 | -0.50% | 0.54x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEPE/USD | 3.599e-06 | 61.21 | -0.30% | 0.26x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | ADA/USD | 0.129685 | 53.27 | -0.01% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XBT/USD | 46696.9 | 52.45 | -0.23% | 0.39x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.265498 | 52.26 | -0.03% | 0.41x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | MON/USD ⭐ | 0.00753 | 41.09 | +0.54% | 1.31x | STRONG 71/100 | HIGH 66/100 | Watch |
| 11 | XPL/USD | 0.02369 | 34.37 | +0.17% | 0.74x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | DCR/USD | 9.514 | 31.02 | -0.07% | 0.28x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 315.19 | 88.07 | +0.14% | 1.66x | 13263 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | BCH/USD ⭐ | 185.03 | 70.45 | +0.10% | 9.58x | 3869 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | MON/USD ⭐ | 0.00762 | 56.00 | +0.54% | 1.31x | 3827 | STRONG 78/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD, BCH/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

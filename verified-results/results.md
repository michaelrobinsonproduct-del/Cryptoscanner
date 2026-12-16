# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T14:50:09.083414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49823394754
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 919ceecf42e08d1cd75f8a12fdbbf07f0d4ac15a (atomic ledger/results publication)
**Ledger generation:** 4392 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.546e-06 | 70.997 | 59.219 | +2.57% | -0.64% | 6.38x | 5.7 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 148.1722 | 70.091 | 67.607 | +2.60% | -0.58% | 1.54x | 11.3 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0993 | 69.898 | 60.376 | +3.01% | -1.10% | 7.53x | 10.1 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 4 | BASED/USD | 0.0522 | 68.013 | 63.950 | +5.60% | -0.55% | 1.68x | 23.0 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8084 | 65.481 | 70.974 | +6.65% | +0.45% | 0.23x | 18.6 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | XMR/USD | 353.63 | 63.788 | 57.705 | +1.24% | -0.16% | 1.69x | 11.9 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 7 | VVV/USD | 23.863 | 63.266 | 70.042 | +3.67% | -0.29% | 0.47x | 16.4 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | SENT/USD | 0.024139 | 62.926 | 69.579 | +6.45% | -0.66% | 0.66x | 12.4 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | POL/USD | 0.05727 | 55.611 | 39.740 | +1.08% | +0.17% | 4.27x | 1.7 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.523 | 54.256 | 41.868 | +0.60% | -0.52% | 4.64x | 5.4 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.32005 | 47.036 | 33.957 | +1.17% | -0.38% | 7.12x | 10.8 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | TRX/USD | 0.279855 | 44.545 | 41.891 | +0.40% | -0.13% | 1.33x | 1.5 | 2026-12-16T14:50:02.741685+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 70.974 | 0.8084 | +0.45% | 0.23x |
| 2 | VVV/USD | 70.042 | 23.863 | -0.29% | 0.47x |
| 3 | SENT/USD | 69.579 | 0.024139 | -0.66% | 0.66x |
| 4 | TAO/USD | 67.607 | 148.1722 | -0.58% | 1.54x |
| 5 | BASED/USD | 63.950 | 0.0522 | -0.55% | 1.68x |
| 6 | ENA/USD | 60.376 | 0.0993 | -1.10% | 7.53x |
| 7 | PEPE/USD | 59.219 | 3.546e-06 | -0.64% | 6.38x |
| 8 | XMR/USD | 57.705 | 353.63 | -0.16% | 1.69x |
| 9 | TRX/USD | 41.891 | 0.279855 | -0.13% | 1.33x |
| 10 | AVAX/USD | 41.868 | 5.523 | -0.52% | 4.64x |
| 11 | POL/USD | 39.740 | 0.05727 | +0.17% | 4.27x |
| 12 | MORPHO/USD | 33.957 | 1.32005 | -0.38% | 7.12x |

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

- Persisted scans: 4392; predictions: 42597; observations: 2655245.
- Matured sampled outcomes across 1/6/24/48h: 125225; gap abstentions: 39944. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49823394754 · **Generation:** 4392 · **Legacy run:** 49823394754
**Main quote time:** 2026-12-16T14:50:09.083414+00:00 · **Legacy report time:** 2026-12-16T14:50:46.592243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.546e-06 | 71.00 | -0.64% | 6.38x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 148.1722 | 70.09 | -0.58% | 1.54x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 3 | ENA/USD | 0.0993 | 69.90 | -1.10% | 7.53x | MODERATE 60/100 | VERY_HIGH 71/100 | Watch |
| 4 | BASED/USD | 0.0522 | 68.01 | -0.55% | 1.68x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 5 | TRUMP/USD | 0.8084 | 65.48 | +0.45% | 0.23x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 6 | XMR/USD | 353.63 | 63.79 | -0.16% | 1.69x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 7 | VVV/USD | 23.863 | 63.27 | -0.29% | 0.47x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | SENT/USD | 0.024139 | 62.93 | -0.66% | 0.66x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 9 | POL/USD | 0.05727 | 55.61 | +0.17% | 4.27x | STRONG 73/100 | HIGH 60/100 | Watch |
| 10 | AVAX/USD | 5.523 | 54.26 | -0.52% | 4.64x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | MORPHO/USD | 1.32005 | 47.04 | -0.38% | 7.12x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 12 | TRX/USD | 0.279855 | 44.55 | -0.13% | 1.33x | WEAK 42/100 | HIGH 61/100 | Watch |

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

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T04:44:29.139613+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49720003883
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5f4085cf10d1e31772153e1c70243e60d093735 (atomic ledger/results publication)
**Ledger generation:** 4337 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.9328 | 91.393 | 81.725 | +4.52% | -0.86% | 2.40x | 9.8 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 42.67 | 90.003 | 88.164 | +5.07% | +0.83% | 0.77x | 4.7 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 24.007 | 85.555 | 75.212 | +4.30% | -0.93% | 4.27x | 7.5 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1403.65 | 80.802 | 67.394 | +1.78% | -0.13% | 2.41x | 0.1 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.06104 | 80.244 | 68.825 | +4.95% | -0.34% | 2.31x | 13.1 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1467 | 72.411 | 69.578 | +6.85% | +1.02% | 0.77x | 13.6 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | SOL/USD | 55.78 | 69.310 | 66.362 | +1.75% | -0.09% | 1.34x | 1.8 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8013 | 66.981 | 67.744 | +5.71% | -0.03% | 0.94x | 10.0 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.6261 | 63.269 | 45.461 | +1.33% | +0.56% | 2.75x | 1.8 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.588 | 61.193 | 51.122 | +1.79% | -0.09% | 2.05x | 1.8 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XMR/USD | 355.57 | 59.641 | 62.761 | +1.79% | +0.03% | 0.67x | 9.6 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 44892.5 | 59.346 | 65.334 | +1.48% | -0.22% | 0.51x | 0.0 | 2026-12-16T04:44:22.979208+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 88.164 | 42.67 | +0.83% | 0.77x |
| 2 | TAO/USD | 81.725 | 150.9328 | -0.86% | 2.40x |
| 3 | VVV/USD | 75.212 | 24.007 | -0.93% | 4.27x |
| 4 | PONS/USD | 69.578 | 0.1467 | +1.02% | 0.77x |
| 5 | FARTCOIN/USD | 68.825 | 0.06104 | -0.34% | 2.31x |
| 6 | TRUMP/USD | 67.744 | 0.8013 | -0.03% | 0.94x |
| 7 | ETH/USD | 67.394 | 1403.65 | -0.13% | 2.41x |
| 8 | SOL/USD | 66.362 | 55.78 | -0.09% | 1.34x |
| 9 | XBT/USD | 65.334 | 44892.5 | -0.22% | 0.51x |
| 10 | XMR/USD | 62.761 | 355.57 | +0.03% | 0.67x |
| 11 | AVAX/USD | 51.122 | 5.588 | -0.09% | 2.05x |
| 12 | PEARL/USD | 45.461 | 1.6261 | +0.56% | 2.75x |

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

- Persisted scans: 4337; predictions: 41938; observations: 2622288.
- Matured sampled outcomes across 1/6/24/48h: 123587; gap abstentions: 39099. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49720003883 · **Generation:** 4337 · **Legacy run:** 49720003883
**Main quote time:** 2026-12-16T04:44:29.139613+00:00 · **Legacy report time:** 2026-12-16T04:45:03.273838+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 150.9328 | 91.39 | -0.86% | 2.40x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 42.67 | 90.00 | +0.83% | 0.77x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 24.007 | 85.55 | -0.93% | 4.27x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1403.65 | 80.80 | -0.13% | 2.41x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | FARTCOIN/USD | 0.06104 | 80.24 | -0.34% | 2.31x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 6 | PONS/USD | 0.1467 | 72.41 | +1.02% | 0.77x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 7 | SOL/USD | 55.78 | 69.31 | -0.09% | 1.34x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | TRUMP/USD | 0.8013 | 66.98 | -0.03% | 0.94x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 9 | PEARL/USD | 1.6261 | 63.27 | +0.56% | 2.75x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | AVAX/USD | 5.588 | 61.19 | -0.09% | 2.05x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | XMR/USD | 355.57 | 59.64 | +0.03% | 0.67x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 44892.5 | 59.35 | -0.22% | 0.51x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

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

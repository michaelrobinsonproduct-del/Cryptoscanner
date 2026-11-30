# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T13:51:16.815492+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46431472334
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2beefb0f0952e0d76fbdb377b61c30e8355e5b47 (atomic ledger/results publication)
**Ledger generation:** 2452 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.3826 | 69.945 | 56.639 | +3.09% | +0.32% | 2.17x | 0.3 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04894 | 69.796 | 61.143 | +4.46% | +0.80% | 1.47x | 8.2 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0579456 | 66.901 | 57.524 | +0.89% | -0.03% | 1.95x | 2.9 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01654 | 62.570 | 66.527 | +5.48% | -0.84% | 1.02x | 6.1 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1213 | 61.870 | 38.515 | +1.42% | +1.67% | 12.21x | 8.2 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ZEC/USD | 760.87 | 61.172 | 60.736 | +1.39% | -0.18% | 1.13x | 8.0 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.07913 | 59.667 | 67.065 | +9.51% | -0.06% | 0.29x | 26.6 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 8 | ICP/USD | 1.933 | 50.900 | 34.863 | +0.78% | +0.21% | 10.60x | 10.4 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12249 | 50.119 | 47.960 | +0.39% | +0.11% | 1.16x | 0.1 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SHIB/USD | 3.652e-06 | 39.316 | 42.892 | +1.76% | -0.14% | 0.71x | 5.5 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07461 | 36.434 | 35.754 | +0.35% | +0.20% | 0.97x | 2.7 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6376 | 33.513 | 37.859 | +1.09% | +0.08% | 0.53x | 4.7 | 2026-11-30T13:51:08.032294+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 67.065 | 0.07913 | -0.06% | 0.29x |
| 2 | 2Z/USD | 66.527 | 0.01654 | -0.84% | 1.02x |
| 3 | SKY/USD | 61.143 | 0.04894 | +0.80% | 1.47x |
| 4 | ZEC/USD | 60.736 | 760.87 | -0.18% | 1.13x |
| 5 | XDG/USD | 57.524 | 0.0579456 | -0.03% | 1.95x |
| 6 | DRV/USD | 56.639 | 0.3826 | +0.32% | 2.17x |
| 7 | XLM/USD | 47.960 | 0.12249 | +0.11% | 1.16x |
| 8 | SHIB/USD | 42.892 | 3.652e-06 | -0.14% | 0.71x |
| 9 | PONS/USD | 38.515 | 0.1213 | +1.67% | 12.21x |
| 10 | DOT/USD | 37.859 | 0.6376 | +0.08% | 0.53x |
| 11 | CC/USD | 35.754 | 0.07461 | +0.20% | 0.97x |
| 12 | ICP/USD | 34.863 | 1.933 | +0.21% | 10.60x |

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

- Persisted scans: 2452; predictions: 21767; observations: 1485674.
- Matured sampled outcomes across 1/6/24/48h: 56230; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46431472334 · **Generation:** 2452 · **Legacy run:** 46431472334
**Main quote time:** 2026-11-30T13:51:16.815492+00:00 · **Legacy report time:** 2026-11-30T13:52:15.600872+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.3826 | 69.95 | +0.32% | 2.17x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04894 | 69.80 | +0.80% | 1.47x | STRONG 90/100 | HIGH 60/100 | Watch |
| 3 | XDG/USD | 0.0579456 | 66.90 | -0.03% | 1.95x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | 2Z/USD | 0.01654 | 62.57 | -0.84% | 1.02x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1213 | 61.87 | +1.67% | 12.21x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 6 | ZEC/USD | 760.87 | 61.17 | -0.18% | 1.13x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | USELESS/USD | 0.07913 | 59.67 | -0.06% | 0.29x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 8 | ICP/USD | 1.933 | 50.90 | +0.21% | 10.60x | STRONG 75/100 | HIGH 66/100 | Watch |
| 9 | XLM/USD ⭐ | 0.12249 | 50.12 | +0.11% | 1.16x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | SHIB/USD | 3.652e-06 | 39.32 | -0.14% | 0.71x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | CC/USD | 0.07461 | 36.43 | +0.20% | 0.97x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | DOT/USD | 0.6376 | 33.51 | +0.08% | 0.53x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.3826 | 82.31 | +0.32% | 2.17x | 4828 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04901 | 76.66 | +0.80% | 1.47x | 4656 | STRONG 93/100 | HIGH 60/100 | Watch |
| 3 | SYRUP/USD | 0.07353 | 73.40 | +1.46% | 2.06x | 1919 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1214 | 54.69 | +1.67% | 12.21x | 4488 | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 5 | XLM/USD ⭐ | 0.12256 | 50.05 | +0.11% | 1.16x | 7794 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DRV/USD, SKY/USD, PONS/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

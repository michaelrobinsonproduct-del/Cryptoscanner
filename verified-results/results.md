# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T15:50:01.817350+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46453806365
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b265f7c36689d6854102c0b5a725316c4f591474 (atomic ledger/results publication)
**Ledger generation:** 2463 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.005844 | 97.817 | 72.211 | +7.98% | +2.12% | 5.00x | 10.3 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | STRONG 99/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04935 | 78.157 | 71.539 | +5.34% | +1.69% | 0.82x | 4.1 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.07855 | 75.952 | 68.986 | +8.70% | +1.54% | 0.93x | 22.9 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.0171 | 71.815 | 61.703 | +9.06% | +2.47% | 0.78x | 29.1 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 764.05 | 69.274 | 65.622 | +1.82% | +1.92% | 0.41x | 4.2 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SHIB/USD | 3.63e-06 | 51.776 | 36.629 | +1.14% | +0.86% | 2.08x | 8.3 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 7 | AAVE/USD | 92.01 | 51.720 | 34.977 | +0.44% | +0.35% | 5.60x | 7.6 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.07157 | 49.626 | 51.393 | +4.16% | +0.21% | 0.72x | 18.2 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XTZ/USD | 0.22433 | 46.673 | 33.570 | +1.33% | +1.03% | 1.79x | 13.8 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SENT/USD | 0.02439 | 38.526 | 42.498 | +2.24% | +0.75% | 0.23x | 7.8 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.187 | 38.051 | 41.950 | +2.19% | +0.96% | 0.13x | 10.1 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6376 | 37.064 | 39.352 | +1.09% | +0.13% | 0.71x | 1.6 | 2026-11-30T15:49:54.790945+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.211 | 0.005844 | +2.12% | 5.00x |
| 2 | SKY/USD | 71.539 | 0.04935 | +1.69% | 0.82x |
| 3 | USELESS/USD | 68.986 | 0.07855 | +1.54% | 0.93x |
| 4 | ZEC/USD | 65.622 | 764.05 | +1.92% | 0.41x |
| 5 | 2Z/USD | 61.703 | 0.0171 | +2.47% | 0.78x |
| 6 | SYRUP/USD | 51.393 | 0.07157 | +0.21% | 0.72x |
| 7 | SENT/USD | 42.498 | 0.02439 | +0.75% | 0.23x |
| 8 | ATOM/USD | 41.950 | 1.187 | +0.96% | 0.13x |
| 9 | DOT/USD | 39.352 | 0.6376 | +0.13% | 0.71x |
| 10 | SHIB/USD | 36.629 | 3.63e-06 | +0.86% | 2.08x |
| 11 | AAVE/USD | 34.977 | 92.01 | +0.35% | 5.60x |
| 12 | XTZ/USD | 33.570 | 0.22433 | +1.03% | 1.79x |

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

- Persisted scans: 2463; predictions: 21898; observations: 1492378.
- Matured sampled outcomes across 1/6/24/48h: 56715; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 188 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46453806365 · **Generation:** 2463 · **Legacy run:** 46453806365
**Main quote time:** 2026-11-30T15:50:01.817350+00:00 · **Legacy report time:** 2026-11-30T15:50:56.003628+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005844 | 97.82 | +2.12% | 5.00x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | SKY/USD | 0.04935 | 78.16 | +1.69% | 0.82x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 3 | USELESS/USD | 0.07855 | 75.95 | +1.54% | 0.93x | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 4 | 2Z/USD | 0.0171 | 71.81 | +2.47% | 0.78x | MODERATE 56/100 | EXTREME 86/100 | Do nothing |
| 5 | ZEC/USD | 764.05 | 69.27 | +1.92% | 0.41x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | SHIB/USD | 3.63e-06 | 51.78 | +0.86% | 2.08x | STRONG 81/100 | HIGH 60/100 | Watch |
| 7 | AAVE/USD | 92.01 | 51.72 | +0.35% | 5.60x | STRONG 81/100 | HIGH 60/100 | Watch |
| 8 | SYRUP/USD ⭐ | 0.07157 | 49.63 | +0.21% | 0.72x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 9 | XTZ/USD | 0.22433 | 46.67 | +1.03% | 1.79x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 10 | SENT/USD | 0.02439 | 38.53 | +0.75% | 0.23x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 11 | ATOM/USD | 1.187 | 38.05 | +0.96% | 0.13x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 12 | DOT/USD | 0.6376 | 37.06 | +0.13% | 0.71x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005839 | 86.24 | +2.28% | 5.96x | 5039 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.07157 | 71.37 | +1.14% | 1.51x | 2048 | STRONG 86/100 | VERY_HIGH 73/100 | Watch |
| 3 | XDG/USD | 0.0575456 | 62.23 | +0.78% | 4.33x | 7202 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SPACE/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

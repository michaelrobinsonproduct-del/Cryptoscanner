# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T22:51:50.055134+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46530873236
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 425aede6b51ca9f25fe517fa77178b4ee16d58e6 (atomic ledger/results publication)
**Ledger generation:** 2504 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 821.28 | 90.858 | 96.469 | +9.44% | -0.19% | 0.53x | 7.1 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | DRV/USD | 0.40569 | 87.439 | 63.407 | +9.31% | +1.81% | 7.85x | 34.9 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.0497 | 73.754 | 77.161 | +3.24% | -0.06% | 0.69x | 1.0 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0588498 | 67.731 | 71.587 | +2.46% | +0.21% | 0.51x | 0.5 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | RE/USD | 0.22198 | 63.863 | 70.257 | +11.86% | -0.20% | 0.46x | 18.4 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04966 | 61.880 | 74.275 | +6.00% | -0.66% | 0.09x | 8.1 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7442 | 55.542 | 63.280 | +4.96% | -0.51% | 0.48x | 13.4 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | SOL/USD | 71.74 | 55.196 | 57.728 | +0.59% | +0.06% | 0.72x | 2.8 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6625 | 54.655 | 61.613 | +1.05% | +0.02% | 0.30x | 1.5 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.123229 | 51.125 | 58.484 | +0.99% | -0.06% | 0.29x | 0.3 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 6.508 | 49.718 | 54.047 | +1.91% | +0.14% | 0.50x | 4.6 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.6528 | 49.032 | 56.926 | +3.50% | +0.17% | 0.13x | 3.1 | 2026-11-30T22:51:41.730302+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.469 | 821.28 | -0.19% | 0.53x |
| 2 | NEAR/USD | 77.161 | 3.0497 | -0.06% | 0.69x |
| 3 | SKY/USD | 74.275 | 0.04966 | -0.66% | 0.09x |
| 4 | XDG/USD | 71.587 | 0.0588498 | +0.21% | 0.51x |
| 5 | RE/USD | 70.257 | 0.22198 | -0.20% | 0.46x |
| 6 | DRV/USD | 63.407 | 0.40569 | +1.81% | 7.85x |
| 7 | TRUMP/USD | 63.280 | 0.7442 | -0.51% | 0.48x |
| 8 | SUI/USD | 61.613 | 0.6625 | +0.02% | 0.30x |
| 9 | XLM/USD | 58.484 | 0.123229 | -0.06% | 0.29x |
| 10 | SOL/USD | 57.728 | 71.74 | +0.06% | 0.72x |
| 11 | DOT/USD | 56.926 | 0.6528 | +0.17% | 0.13x |
| 12 | AVAX/USD | 54.047 | 6.508 | +0.14% | 0.50x |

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

- Persisted scans: 2504; predictions: 22344; observations: 1517388.
- Matured sampled outcomes across 1/6/24/48h: 58407; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46530873236 · **Generation:** 2504 · **Legacy run:** 46530873236
**Main quote time:** 2026-11-30T22:51:50.055134+00:00 · **Legacy report time:** 2026-11-30T22:52:44.722238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 821.28 | 90.86 | -0.19% | 0.53x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | DRV/USD | 0.40569 | 87.44 | +1.81% | 7.85x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 3 | NEAR/USD | 3.0497 | 73.75 | -0.06% | 0.69x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | XDG/USD | 0.0588498 | 67.73 | +0.21% | 0.51x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | RE/USD | 0.22198 | 63.86 | -0.20% | 0.46x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 6 | SKY/USD | 0.04966 | 61.88 | -0.66% | 0.09x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 7 | TRUMP/USD | 0.7442 | 55.54 | -0.51% | 0.48x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 8 | SOL/USD | 71.74 | 55.20 | +0.06% | 0.72x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.6625 | 54.66 | +0.02% | 0.30x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.123229 | 51.12 | -0.06% | 0.29x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AVAX/USD | 6.508 | 49.72 | +0.14% | 0.50x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.6528 | 49.03 | +0.17% | 0.13x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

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

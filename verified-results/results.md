# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:41:20.481158+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46519043788
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1641a1f8b5d00fb39316a3bbe3ab86a39c3655c5 (atomic ledger/results publication)
**Ledger generation:** 2497 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 776.62 | 78.470 | 76.543 | +3.49% | +0.19% | 1.10x | 5.8 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.08084 | 77.292 | 77.610 | +11.87% | +1.33% | 0.30x | 6.2 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | RE/USD | 0.22035 | 63.240 | 67.108 | +11.04% | -0.58% | 0.90x | 24.5 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | QNT/USD | 136.95 | 59.344 | 41.626 | +0.67% | +0.54% | 5.67x | 7.3 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.058069 | 52.668 | 60.505 | +1.10% | +0.25% | 0.09x | 0.0 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9734 | 51.742 | 57.050 | +0.65% | +0.17% | 0.38x | 5.0 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AAVE/USD | 93.99 | 47.728 | 50.970 | +2.60% | +0.40% | 0.48x | 7.5 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6437 | 44.826 | 47.057 | +2.06% | +0.33% | 0.61x | 1.6 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | LUNA/USD | 4.701e-05 | 44.370 | 45.051 | +2.13% | +0.75% | 0.56x | 2.1 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.492e-06 | 38.965 | 42.278 | +0.60% | +0.20% | 0.57x | 5.7 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BAT/USD | 0.07414 | 34.887 | 33.298 | +0.83% | +0.04% | 1.14x | 6.7 | 2026-11-30T21:41:11.690046+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 77.610 | 0.08084 | +1.33% | 0.30x |
| 2 | ZEC/USD | 76.543 | 776.62 | +0.19% | 1.10x |
| 3 | RE/USD | 67.108 | 0.22035 | -0.58% | 0.90x |
| 4 | XDG/USD | 60.505 | 0.058069 | +0.25% | 0.09x |
| 5 | NEAR/USD | 57.050 | 2.9734 | +0.17% | 0.38x |
| 6 | AAVE/USD | 50.970 | 93.99 | +0.40% | 0.48x |
| 7 | DOT/USD | 47.057 | 0.6437 | +0.33% | 0.61x |
| 8 | LUNA/USD | 45.051 | 4.701e-05 | +0.75% | 0.56x |
| 9 | PEPE/USD | 42.278 | 3.492e-06 | +0.20% | 0.57x |
| 10 | QNT/USD | 41.626 | 136.95 | +0.54% | 5.67x |
| 11 | BAT/USD | 33.298 | 0.07414 | +0.04% | 1.14x |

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

- Persisted scans: 2497; predictions: 22262; observations: 1513118.
- Matured sampled outcomes across 1/6/24/48h: 58128; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46519043788 · **Generation:** 2497 · **Legacy run:** 46519043788
**Main quote time:** 2026-11-30T21:41:20.481158+00:00 · **Legacy report time:** 2026-11-30T21:42:16.070303+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 776.62 | 78.47 | +0.19% | 1.10x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | USELESS/USD | 0.08084 | 77.29 | +1.33% | 0.30x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |
| 3 | RE/USD | 0.22035 | 63.24 | -0.58% | 0.90x | WEAK 27/100 | EXTREME 85/100 | Do nothing |
| 4 | QNT/USD | 136.95 | 59.34 | +0.54% | 5.67x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD | 0.058069 | 52.67 | +0.25% | 0.09x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.9734 | 51.74 | +0.17% | 0.38x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | AAVE/USD | 93.99 | 47.73 | +0.40% | 0.48x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 8 | DOT/USD | 0.6437 | 44.83 | +0.33% | 0.61x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 9 | LUNA/USD | 4.701e-05 | 44.37 | +0.75% | 0.56x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 10 | PEPE/USD | 3.492e-06 | 38.97 | +0.20% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | BAT/USD | 0.07414 | 34.89 | +0.04% | 1.14x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 777.16 | 83.37 | +0.19% | 1.10x | 24772 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

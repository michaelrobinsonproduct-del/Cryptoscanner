# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:51:26.606329+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46520762706
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 249df15eebcc4059e1dcaafe98ebd6a7b92c7bc7 (atomic ledger/results publication)
**Ledger generation:** 2498 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 784.83 | 105.341 | 84.995 | +4.59% | +1.35% | 2.36x | 4.2 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XTEN/USD | 0.1454 | 62.865 | 66.516 | +3.71% | +0.48% | 0.39x | 20.7 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9854 | 62.606 | 60.742 | +1.06% | +0.75% | 0.81x | 3.3 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 4 | RE/USD | 0.21882 | 56.331 | 67.927 | +10.26% | -0.72% | 0.20x | 22.8 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | XDG/USD | 0.0581014 | 54.075 | 60.596 | +1.16% | +0.36% | 0.17x | 0.6 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.6445 | 48.787 | 47.891 | +2.19% | +0.44% | 0.87x | 1.6 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 7 | AAVE/USD | 94.06 | 45.972 | 52.616 | +2.67% | +0.34% | 0.17x | 5.3 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | BAT/USD | 0.07449 | 40.488 | 37.335 | +1.31% | +0.40% | 1.11x | 5.4 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.485e-06 | 37.803 | 40.693 | +0.40% | +0.23% | 0.60x | 5.7 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002681 | 34.642 | 37.764 | +0.71% | +0.75% | 0.31x | 11.2 | 2026-11-30T21:51:18.832097+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 84.995 | 784.83 | +1.35% | 2.36x |
| 2 | RE/USD | 67.927 | 0.21882 | -0.72% | 0.20x |
| 3 | XTEN/USD | 66.516 | 0.1454 | +0.48% | 0.39x |
| 4 | NEAR/USD | 60.742 | 2.9854 | +0.75% | 0.81x |
| 5 | XDG/USD | 60.596 | 0.0581014 | +0.36% | 0.17x |
| 6 | AAVE/USD | 52.616 | 94.06 | +0.34% | 0.17x |
| 7 | DOT/USD | 47.891 | 0.6445 | +0.44% | 0.87x |
| 8 | PEPE/USD | 40.693 | 3.485e-06 | +0.23% | 0.60x |
| 9 | PUMP/USD | 37.764 | 0.002681 | +0.75% | 0.31x |
| 10 | BAT/USD | 37.335 | 0.07449 | +0.40% | 1.11x |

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

- Persisted scans: 2498; predictions: 22272; observations: 1513728.
- Matured sampled outcomes across 1/6/24/48h: 58167; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46520762706 · **Generation:** 2498 · **Legacy run:** 46520762706
**Main quote time:** 2026-11-30T21:51:26.606329+00:00 · **Legacy report time:** 2026-11-30T21:52:10.276290+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 784.83 | 105.34 | +1.35% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XTEN/USD | 0.1454 | 62.86 | +0.48% | 0.39x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 3 | NEAR/USD | 2.9854 | 62.61 | +0.75% | 0.81x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | RE/USD | 0.21882 | 56.33 | -0.72% | 0.20x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 5 | XDG/USD | 0.0581014 | 54.07 | +0.36% | 0.17x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.6445 | 48.79 | +0.44% | 0.87x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 7 | AAVE/USD | 94.06 | 45.97 | +0.34% | 0.17x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 8 | BAT/USD | 0.07449 | 40.49 | +0.40% | 1.11x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 9 | PEPE/USD | 3.485e-06 | 37.80 | +0.23% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | PUMP/USD | 0.002681 | 34.64 | +0.75% | 0.31x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 785 | 97.00 | +1.35% | 2.36x | 24845 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

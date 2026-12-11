# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T15:05:23.252832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48808399151
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7eaebab298559d25e8748075784339a388dc54f8 (atomic ledger/results publication)
**Ledger generation:** 3804 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.97 | 78.156 | 71.909 | +2.61% | -0.30% | 1.77x | 2.7 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.0986 | 74.015 | 64.712 | +2.11% | +0.37% | 1.75x | 10.2 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.119047 | 70.644 | 53.586 | +1.50% | +0.41% | 7.93x | 7.8 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PONS/USD | 0.1152 | 69.358 | 72.486 | +9.09% | -0.52% | 0.95x | 8.7 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SENT/USD | 0.02509 | 66.732 | 70.327 | +8.10% | -0.32% | 0.80x | 11.2 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | GRASS/USD | 0.3212 | 66.565 | 69.467 | +5.69% | +0.25% | 0.58x | 21.9 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0948 | 63.956 | 50.011 | +2.05% | -0.21% | 3.69x | 10.6 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 8 | FHE/USD | 0.01918 | 62.530 | 68.119 | +7.03% | -1.59% | 1.24x | 15.7 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | WEAK 36/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | TON/USD | 0.761 | 54.456 | 42.720 | +2.42% | -0.65% | 2.81x | 13.2 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | DOT/USD | 0.54 | 51.564 | 41.877 | +1.29% | -1.06% | 2.88x | 1.9 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65088 | 48.523 | 37.132 | +0.29% | -0.16% | 2.22x | 2.6 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | LUNA/USD | 3.939e-05 | 47.495 | 33.508 | +1.29% | -0.20% | 3.13x | 12.7 | 2026-12-11T15:05:16.252706+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.486 | 0.1152 | -0.52% | 0.95x |
| 2 | LTC/USD | 71.909 | 36.97 | -0.30% | 1.77x |
| 3 | SENT/USD | 70.327 | 0.02509 | -0.32% | 0.80x |
| 4 | GRASS/USD | 69.467 | 0.3212 | +0.25% | 0.58x |
| 5 | FHE/USD | 68.119 | 0.01918 | -1.59% | 1.24x |
| 6 | ALGO/USD | 64.712 | 0.0986 | +0.37% | 1.75x |
| 7 | XLM/USD | 53.586 | 0.119047 | +0.41% | 7.93x |
| 8 | ENA/USD | 50.011 | 0.0948 | -0.21% | 3.69x |
| 9 | TON/USD | 42.720 | 0.761 | -0.65% | 2.81x |
| 10 | DOT/USD | 41.877 | 0.54 | -1.06% | 2.88x |
| 11 | AUD/USD | 37.132 | 0.65088 | -0.16% | 2.22x |
| 12 | LUNA/USD | 33.508 | 3.939e-05 | -0.20% | 3.13x |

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

- Persisted scans: 3804; predictions: 35899; observations: 2302542.
- Matured sampled outcomes across 1/6/24/48h: 102751; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48808399151 · **Generation:** 3804 · **Legacy run:** 48808399151
**Main quote time:** 2026-12-11T15:05:23.252832+00:00 · **Legacy report time:** 2026-12-11T15:06:08.267813+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 36.97 | 78.16 | -0.30% | 1.77x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.0986 | 74.02 | +0.37% | 1.75x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.119047 | 70.64 | +0.41% | 7.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD | 0.1152 | 69.36 | -0.52% | 0.95x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 5 | SENT/USD | 0.02509 | 66.73 | -0.32% | 0.80x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 6 | GRASS/USD | 0.3212 | 66.56 | +0.25% | 0.58x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 7 | ENA/USD | 0.0948 | 63.96 | -0.21% | 3.69x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 8 | FHE/USD | 0.01918 | 62.53 | -1.59% | 1.24x | WEAK 36/100 | EXTREME 90/100 | Do nothing |
| 9 | TON/USD | 0.761 | 54.46 | -0.65% | 2.81x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 10 | DOT/USD | 0.54 | 51.56 | -1.06% | 2.88x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | AUD/USD | 0.65088 | 48.52 | -0.16% | 2.22x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | LUNA/USD | 3.939e-05 | 47.49 | -0.20% | 3.13x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.119029 | 66.49 | +0.41% | 7.93x | 8429 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.0986 | 66.44 | +0.37% | 1.75x | 16206 | STRONG 83/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

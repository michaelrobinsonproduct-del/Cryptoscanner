# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T14:02:05.945160+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49303315789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa2d44cb1a46eab54d41531f612383f2ea7c9fce (atomic ledger/results publication)
**Ledger generation:** 4117 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 157.8279 | 114.509 | 96.214 | +6.44% | +0.66% | 4.01x | 5.4 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 62.66 | 84.911 | 67.187 | +1.97% | +0.54% | 11.19x | 3.2 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00739 | 69.846 | 77.476 | +9.32% | +0.14% | 0.17x | 13.5 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | WOO/USD | 0.012875 | 66.164 | 61.220 | +6.34% | -1.47% | 2.23x | 28.4 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.81 | 64.796 | 69.696 | +10.55% | +0.52% | 0.25x | 18.5 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | UNI/USD | 4.022 | 62.498 | 48.168 | +1.67% | -0.13% | 3.22x | 5.0 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5795 | 57.636 | 42.378 | +0.40% | +0.05% | 25.73x | 1.7 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | POL/USD | 0.06171 | 49.075 | 33.589 | +0.75% | +0.10% | 2.90x | 4.9 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 9 | STRK/USD | 0.03861 | 48.881 | 35.555 | +0.52% | -0.33% | 7.41x | 13.0 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5642 | 47.509 | 41.783 | +1.42% | +0.43% | 1.36x | 1.8 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003228 | 44.740 | 30.358 | +0.40% | -0.12% | 20.47x | 9.3 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 12 | MOG/USD | 6.065e-08 | 41.459 | 61.891 | +9.83% | -2.55% | 0.23x | 31.4 | 2026-12-14T14:01:59.066057+00:00 | Not calibrated | WEAK 16/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.214 | 157.8279 | +0.66% | 4.01x |
| 2 | MON/USD | 77.476 | 0.00739 | +0.14% | 0.17x |
| 3 | TRUMP/USD | 69.696 | 0.81 | +0.52% | 0.25x |
| 4 | HYPE/USD | 67.187 | 62.66 | +0.54% | 11.19x |
| 5 | MOG/USD | 61.891 | 6.065e-08 | -2.55% | 0.23x |
| 6 | WOO/USD | 61.220 | 0.012875 | -1.47% | 2.23x |
| 7 | UNI/USD | 48.168 | 4.022 | -0.13% | 3.22x |
| 8 | SUI/USD | 42.378 | 0.5795 | +0.05% | 25.73x |
| 9 | DOT/USD | 41.783 | 0.5642 | +0.43% | 1.36x |
| 10 | STRK/USD | 35.555 | 0.03861 | -0.33% | 7.41x |
| 11 | POL/USD | 33.589 | 0.06171 | +0.10% | 2.90x |
| 12 | PENGU/USD | 30.358 | 0.003228 | -0.12% | 20.47x |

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

- Persisted scans: 4117; predictions: 39577; observations: 2490790.
- Matured sampled outcomes across 1/6/24/48h: 117427; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49303315789 · **Generation:** 4117 · **Legacy run:** 49303315789
**Main quote time:** 2026-12-14T14:02:05.945160+00:00 · **Legacy report time:** 2026-12-14T14:02:55.741720+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 157.8279 | 114.51 | +0.66% | 4.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.66 | 84.91 | +0.54% | 11.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00739 | 69.85 | +0.14% | 0.17x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | WOO/USD | 0.012875 | 66.16 | -1.47% | 2.23x | MODERATE 53/100 | EXTREME 89/100 | Do nothing |
| 5 | TRUMP/USD | 0.81 | 64.80 | +0.52% | 0.25x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 6 | UNI/USD | 4.022 | 62.50 | -0.13% | 3.22x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5795 | 57.64 | +0.05% | 25.73x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | POL/USD | 0.06171 | 49.08 | +0.10% | 2.90x | STRONG 70/100 | HIGH 67/100 | Watch |
| 9 | STRK/USD | 0.03861 | 48.88 | -0.33% | 7.41x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 10 | DOT/USD | 0.5642 | 47.51 | +0.43% | 1.36x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 11 | PENGU/USD | 0.003228 | 44.74 | -0.12% | 20.47x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 12 | MOG/USD | 6.065e-08 | 41.46 | -2.55% | 0.23x | WEAK 16/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 157.7559 | 94.34 | +0.66% | 4.01x | 7118 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 62.76 | 77.65 | +0.54% | 11.19x | 10451 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

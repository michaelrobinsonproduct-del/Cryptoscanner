# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T22:55:27.655243+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48892512343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 92c60fad5826a85b2723d4c1762e0cf52df7e21d (atomic ledger/results publication)
**Ledger generation:** 3840 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.97 | 102.102 | 97.433 | +8.16% | +0.03% | 1.45x | 5.1 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122859 | 97.593 | 85.575 | +4.75% | -0.05% | 2.23x | 2.6 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10156 | 94.472 | 86.814 | +5.18% | +0.33% | 1.60x | 8.9 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XPL/USD | 0.02559 | 89.446 | 72.416 | +8.71% | +2.28% | 1.56x | 11.7 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | BCH/USD | 190.52 | 80.859 | 69.040 | +4.84% | -0.64% | 7.15x | 4.2 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025912 | 70.960 | 75.903 | +11.64% | +0.30% | 0.35x | 0.4 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0472099 | 67.800 | 53.600 | +0.67% | +0.14% | 2.35x | 0.1 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PAXG/USD | 3701.83 | 66.370 | 51.624 | +1.46% | -0.05% | 3.24x | 0.0 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.19668 | 62.794 | 55.559 | +0.33% | +0.01% | 1.72x | 3.4 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 145.4864 | 52.929 | 53.441 | +0.57% | +0.02% | 0.94x | 6.1 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.576 | 51.420 | 60.547 | +1.02% | +0.05% | 0.06x | 1.7 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETC/USD | 4.595 | 46.950 | 34.319 | +0.79% | +0.20% | 2.17x | 4.4 | 2026-12-11T22:55:20.979360+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.433 | 38.97 | +0.03% | 1.45x |
| 2 | ALGO/USD | 86.814 | 0.10156 | +0.33% | 1.60x |
| 3 | XLM/USD | 85.575 | 0.122859 | -0.05% | 2.23x |
| 4 | SENT/USD | 75.903 | 0.025912 | +0.30% | 0.35x |
| 5 | XPL/USD | 72.416 | 0.02559 | +2.28% | 1.56x |
| 6 | BCH/USD | 69.040 | 190.52 | -0.64% | 7.15x |
| 7 | SUI/USD | 60.547 | 0.576 | +0.05% | 0.06x |
| 8 | LINK/USD | 55.559 | 7.19668 | +0.01% | 1.72x |
| 9 | XDG/USD | 53.600 | 0.0472099 | +0.14% | 2.35x |
| 10 | TAO/USD | 53.441 | 145.4864 | +0.02% | 0.94x |
| 11 | PAXG/USD | 51.624 | 3701.83 | -0.05% | 3.24x |
| 12 | ETC/USD | 34.319 | 4.595 | +0.20% | 2.17x |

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

- Persisted scans: 3840; predictions: 36331; observations: 2324126.
- Matured sampled outcomes across 1/6/24/48h: 104512; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 751 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48892512343 · **Generation:** 3840 · **Legacy run:** 48892512343
**Main quote time:** 2026-12-11T22:55:27.655243+00:00 · **Legacy report time:** 2026-12-11T22:56:07.588325+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.97 | 102.10 | +0.03% | 1.45x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD | 0.122859 | 97.59 | -0.05% | 2.23x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10156 | 94.47 | +0.33% | 1.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XPL/USD ⭐ | 0.02559 | 89.45 | +2.28% | 1.56x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 5 | BCH/USD | 190.52 | 80.86 | -0.64% | 7.15x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD | 0.025912 | 70.96 | +0.30% | 0.35x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 7 | XDG/USD | 0.0472099 | 67.80 | +0.14% | 2.35x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | PAXG/USD | 3701.83 | 66.37 | -0.05% | 3.24x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 7.19668 | 62.79 | +0.01% | 1.72x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 145.4864 | 52.93 | +0.02% | 0.94x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.576 | 51.42 | +0.05% | 0.06x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETC/USD | 4.595 | 46.95 | +0.20% | 2.17x | MODERATE 68/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10148 | 89.59 | +0.33% | 1.60x | 14983 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XPL/USD ⭐ | 0.02559 | 81.06 | +2.28% | 1.56x | 4482 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

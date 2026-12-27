# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T12:41:47.960151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52109278447
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc009b33d90d452cf1e6c50597bc047c0018b77e (atomic ledger/results publication)
**Ledger generation:** 5572 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GWEI/USD | 0.017127 | 89.408 | 51.159 | +4.40% | +4.65% | 4.73x | 22.9 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | LTC/USD | 42.75 | 69.410 | 53.825 | +1.35% | +0.12% | 4.40x | 2.3 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | UNI/USD | 4.6811 | 61.798 | 60.001 | +3.02% | +0.59% | 0.88x | 5.6 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1592.18 | 56.705 | 61.205 | +0.89% | -0.03% | 0.56x | 0.1 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | XBT/USD | 49773.3 | 55.145 | 61.737 | +0.96% | -0.10% | 0.39x | 0.0 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TAO/USD | 186.2836 | 52.770 | 54.017 | +0.31% | +0.03% | 0.86x | 6.3 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03884 | 51.770 | 47.275 | +1.30% | +0.08% | 1.41x | 2.6 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10785 | 50.679 | 59.937 | +1.59% | -0.22% | 0.19x | 0.9 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.70033 | 50.342 | 48.050 | +1.63% | +0.58% | 0.94x | 13.3 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 60.32 | 49.803 | 58.844 | +0.67% | -0.03% | 0.11x | 1.7 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 95.37 | 40.677 | 33.513 | +0.48% | -0.21% | 1.82x | 4.2 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5744 | 38.780 | 46.048 | +0.74% | -0.07% | 0.31x | 1.7 | 2026-12-27T12:41:40.371560+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.737 | 49773.3 | -0.10% | 0.39x |
| 2 | ETH/USD | 61.205 | 1592.18 | -0.03% | 0.56x |
| 3 | UNI/USD | 60.001 | 4.6811 | +0.59% | 0.88x |
| 4 | ALGO/USD | 59.937 | 0.10785 | -0.22% | 0.19x |
| 5 | SOL/USD | 58.844 | 60.32 | -0.03% | 0.11x |
| 6 | TAO/USD | 54.017 | 186.2836 | +0.03% | 0.86x |
| 7 | LTC/USD | 53.825 | 42.75 | +0.12% | 4.40x |
| 8 | GWEI/USD | 51.159 | 0.017127 | +4.65% | 4.73x |
| 9 | DGAI/USD | 48.050 | 0.70033 | +0.58% | 0.94x |
| 10 | NIGHT/USD | 47.275 | 0.03884 | +0.08% | 1.41x |
| 11 | SUI/USD | 46.048 | 0.5744 | -0.07% | 0.31x |
| 12 | AAVE/USD | 33.513 | 95.37 | -0.21% | 1.82x |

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

- Persisted scans: 5572; predictions: 53740; observations: 3364783.
- Matured sampled outcomes across 1/6/24/48h: 162890; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52109278447 · **Generation:** 5572 · **Legacy run:** 52109278447
**Main quote time:** 2026-12-27T12:41:47.960151+00:00 · **Legacy report time:** 2026-12-27T12:42:18.025467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GWEI/USD ⭐ | 0.017127 | 89.41 | +4.65% | 4.73x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | LTC/USD ⭐ | 42.75 | 69.41 | +0.12% | 4.40x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD | 4.6811 | 61.80 | +0.59% | 0.88x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1592.18 | 56.70 | -0.03% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | XBT/USD | 49773.3 | 55.15 | -0.10% | 0.39x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TAO/USD | 186.2836 | 52.77 | +0.03% | 0.86x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03884 | 51.77 | +0.08% | 1.41x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | ALGO/USD | 0.10785 | 50.68 | -0.22% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DGAI/USD | 0.70033 | 50.34 | +0.58% | 0.94x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 60.32 | 49.80 | -0.03% | 0.11x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AAVE/USD | 95.37 | 40.68 | -0.21% | 1.82x | WEAK 40/100 | HIGH 66/100 | Watch |
| 12 | SUI/USD | 0.5744 | 38.78 | -0.07% | 0.31x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GWEI/USD ⭐ | 0.017059 | 79.52 | +4.65% | 4.73x | 1752 | STRONG 95/100 | VERY_HIGH 82/100 | Watch |
| 2 | LTC/USD ⭐ | 42.76 | 66.50 | +0.12% | 4.40x | 9046 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.06224 | 62.70 | +1.05% | 7.46x | 6638 | STRONG 81/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03888 | 56.30 | +0.08% | 1.41x | 23899 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** GWEI/USD, LTC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

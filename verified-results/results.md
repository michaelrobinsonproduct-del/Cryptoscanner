# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T14:10:59.992526+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48983263893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9905e18e417b8514035637f6ccc7eb4c3ac18792 (atomic ledger/results publication)
**Ledger generation:** 3907 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FLR/USD | 0.00435 | 98.017 | 69.361 | +8.40% | +2.73% | 3.21x | 13.8 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 99/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ZEC/USD | 741.11 | 92.398 | 75.969 | +3.37% | +0.29% | 2.62x | 5.3 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 60.3 | 76.153 | 59.906 | +0.82% | +0.25% | 7.18x | 1.7 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 58.27 | 70.418 | 66.116 | +1.71% | +0.43% | 1.21x | 1.7 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1471.75 | 68.993 | 66.055 | +1.58% | +0.37% | 1.11x | 0.1 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 47950 | 67.246 | 70.163 | +2.17% | +0.34% | 0.54x | 0.0 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 39.26 | 66.867 | 63.317 | +1.55% | +1.08% | 0.81x | 5.1 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78526 | 65.287 | 65.037 | +1.44% | +0.34% | 0.86x | 0.1 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.80012 | 64.252 | 61.944 | +4.18% | +0.38% | 1.04x | 22.9 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5836 | 59.230 | 52.721 | +1.11% | +0.33% | 1.49x | 3.4 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | UNI/USD | 3.7842 | 54.107 | 37.675 | +0.34% | +0.29% | 3.23x | 4.8 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04688 | 50.591 | 37.935 | +0.54% | +0.15% | 2.19x | 4.3 | 2026-12-12T14:10:54.087337+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.969 | 741.11 | +0.29% | 2.62x |
| 2 | XBT/USD | 70.163 | 47950 | +0.34% | 0.54x |
| 3 | FLR/USD | 69.361 | 0.00435 | +2.73% | 3.21x |
| 4 | SOL/USD | 66.116 | 58.27 | +0.43% | 1.21x |
| 5 | ETH/USD | 66.055 | 1471.75 | +0.37% | 1.11x |
| 6 | XRP/USD | 65.037 | 0.78526 | +0.34% | 0.86x |
| 7 | LTC/USD | 63.317 | 39.26 | +1.08% | 0.81x |
| 8 | DGAI/USD | 61.944 | 0.80012 | +0.38% | 1.04x |
| 9 | HYPE/USD | 59.906 | 60.3 | +0.25% | 7.18x |
| 10 | SUI/USD | 52.721 | 0.5836 | +0.33% | 1.49x |
| 11 | HBAR/USD | 37.935 | 0.04688 | +0.15% | 2.19x |
| 12 | UNI/USD | 37.675 | 3.7842 | +0.29% | 3.23x |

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

- Persisted scans: 3907; predictions: 37121; observations: 2364392.
- Matured sampled outcomes across 1/6/24/48h: 107575; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 828 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48983263893 · **Generation:** 3907 · **Legacy run:** 48983263893
**Main quote time:** 2026-12-12T14:10:59.992526+00:00 · **Legacy report time:** 2026-12-12T14:11:50.520128+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FLR/USD ⭐ | 0.00435 | 98.02 | +2.73% | 3.21x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | ZEC/USD ⭐ | 741.11 | 92.40 | +0.29% | 2.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 60.3 | 76.15 | +0.25% | 7.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 58.27 | 70.42 | +0.43% | 1.21x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1471.75 | 68.99 | +0.37% | 1.11x | STRONG 79/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 47950 | 67.25 | +0.34% | 0.54x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 39.26 | 66.87 | +1.08% | 0.81x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.78526 | 65.29 | +0.34% | 0.86x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.80012 | 64.25 | +0.38% | 1.04x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 10 | SUI/USD | 0.5836 | 59.23 | +0.33% | 1.49x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | UNI/USD | 3.7842 | 54.11 | +0.29% | 3.23x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | HBAR/USD | 0.04688 | 50.59 | +0.15% | 2.19x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 741.89 | 93.54 | +0.29% | 2.62x | 20430 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.80036 | 79.79 | +0.38% | 1.04x | 36943 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | FLR/USD ⭐ | 0.00433 | 79.49 | +2.73% | 3.21x | 1769 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1471.06 | 71.85 | +0.37% | 1.11x | 33050 | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD ⭐ | 58.21 | 66.55 | +0.43% | 1.21x | 33085 | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD ⭐ | 60.3 | 63.95 | +0.25% | 7.18x | 9929 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** FLR/USD, ZEC/USD, HYPE/USD, SOL/USD, ETH/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

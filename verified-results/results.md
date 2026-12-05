# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T13:25:08.345988+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47524377529
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d8021ffd14d90f7316b359b825e192a1e6bc0d19 (atomic ledger/results publication)
**Ledger generation:** 3129 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.35871 | 86.809 | 72.621 | +5.36% | +2.74% | 1.05x | 9.8 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 21.958 | 74.052 | 59.830 | +1.57% | +1.58% | 1.63x | 12.3 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CT/USD | 0.1324 | 73.391 | 65.275 | +6.69% | +1.92% | 0.85x | 22.7 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | BILL/USD | 0.003363 | 73.297 | 65.568 | +5.75% | +1.36% | 1.09x | 14.8 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04046 | 51.265 | 34.777 | +1.15% | +0.30% | 5.16x | 17.3 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03452 | 50.887 | 21.431 | +0.67% | +2.89% | 3.27x | 29.1 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.6934 | 48.916 | 28.807 | +0.61% | +2.85% | 1.59x | 24.5 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.81724 | 46.145 | 41.038 | +1.71% | +1.42% | 0.80x | 29.5 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | TON/USD | 0.702 | 43.908 | 41.123 | +2.18% | +1.45% | 0.56x | 28.4 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PI/USD | 0.04571 | 32.487 | 28.188 | +0.42% | +1.02% | 0.92x | 11.0 | 2026-12-05T13:25:05.181537+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 72.621 | 0.35871 | +2.74% | 1.05x |
| 2 | BILL/USD | 65.568 | 0.003363 | +1.36% | 1.09x |
| 3 | CT/USD | 65.275 | 0.1324 | +1.92% | 0.85x |
| 4 | VVV/USD | 59.830 | 21.958 | +1.58% | 1.63x |
| 5 | TON/USD | 41.123 | 0.702 | +1.45% | 0.56x |
| 6 | DGAI/USD | 41.038 | 0.81724 | +1.42% | 0.80x |
| 7 | SKY/USD | 34.777 | 0.04046 | +0.30% | 5.16x |
| 8 | TRUMP/USD | 28.807 | 0.6934 | +2.85% | 1.59x |
| 9 | PI/USD | 28.188 | 0.04571 | +1.02% | 0.92x |
| 10 | MEGA/USD | 21.431 | 0.03452 | +2.89% | 3.27x |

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

- Persisted scans: 3129; predictions: 28521; observations: 1897649.
- Matured sampled outcomes across 1/6/24/48h: 78878; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47524377529 · **Generation:** 3129 · **Legacy run:** 47524377529
**Main quote time:** 2026-12-05T13:25:08.345988+00:00 · **Legacy report time:** 2026-12-05T13:25:36.720605+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.35871 | 86.81 | +2.74% | 1.05x | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 21.958 | 74.05 | +1.58% | 1.63x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 3 | CT/USD | 0.1324 | 73.39 | +1.92% | 0.85x | MODERATE 57/100 | EXTREME 86/100 | Do nothing |
| 4 | BILL/USD ⭐ | 0.003363 | 73.30 | +1.36% | 1.09x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04046 | 51.26 | +0.30% | 5.16x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 6 | MEGA/USD ⭐ | 0.03452 | 50.89 | +2.89% | 3.27x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 7 | TRUMP/USD ⭐ | 0.6934 | 48.92 | +2.85% | 1.59x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 8 | DGAI/USD | 0.81724 | 46.14 | +1.42% | 0.80x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 9 | TON/USD | 0.702 | 43.91 | +1.45% | 0.56x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 10 | PI/USD | 0.04571 | 32.49 | +1.02% | 0.92x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.35871 | 84.16 | +2.74% | 1.05x | 8696 | STRONG 82/100 | HIGH 68/100 | Watch |
| 2 | BILL/USD ⭐ | 0.003363 | 76.07 | +1.36% | 1.09x | 3808 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | VVV/USD ⭐ | 22.084 | 70.08 | +1.58% | 1.63x | 15878 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | SKY/USD ⭐ | 0.04053 | 50.03 | +0.30% | 5.16x | 6654 | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 5 | USELESS/USD | 0.06886 | 44.71 | +2.18% | 1.80x | 6061 | MODERATE 52/100 | VERY_HIGH 77/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.6934 | 43.74 | +2.85% | 1.59x | 5511 | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | MEGA/USD ⭐ | 0.03452 | 40.23 | +2.89% | 3.27x | 1849 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ASTER/USD, VVV/USD, BILL/USD, SKY/USD, MEGA/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

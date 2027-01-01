# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T15:47:06.946305+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53160135084
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f9f9b9c36cf6658b4395b3899157d29d19152a92 (atomic ledger/results publication)
**Ledger generation:** 6163 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.511 | 113.323 | 89.642 | +7.98% | +1.74% | 3.74x | 6.1 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6818 | 91.956 | 96.456 | +7.39% | -0.54% | 0.82x | 7.1 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ADA/USD | 0.129219 | 80.436 | 78.562 | +3.71% | +0.29% | 1.04x | 4.8 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.10409 | 79.632 | 77.380 | +7.19% | +0.07% | 1.19x | 17.3 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LINK/USD | 7.49923 | 77.944 | 62.453 | +1.33% | +0.10% | 32.03x | 3.7 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5396 | 76.798 | 61.613 | +3.47% | +0.04% | 17.04x | 3.7 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 72.16 | 76.015 | 75.420 | +3.12% | +0.18% | 0.97x | 2.8 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74563 | 73.702 | 61.433 | +0.93% | +0.14% | 2.15x | 0.1 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04299 | 70.869 | 76.780 | +5.96% | +0.07% | 0.37x | 2.3 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5592 | 69.517 | 66.749 | +1.84% | +0.18% | 1.19x | 1.8 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DRIFT/USD | 0.006482 | 68.176 | 68.710 | +8.38% | +0.78% | 0.56x | 15.5 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | STRK/USD | 0.07907 | 65.587 | 64.281 | +2.50% | +0.37% | 0.95x | 16.5 | 2027-01-01T15:47:00.932382+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.456 | 2.6818 | -0.54% | 0.82x |
| 2 | VVV/USD | 89.642 | 37.511 | +1.74% | 3.74x |
| 3 | ADA/USD | 78.562 | 0.129219 | +0.29% | 1.04x |
| 4 | USELESS/USD | 77.380 | 0.10409 | +0.07% | 1.19x |
| 5 | NIGHT/USD | 76.780 | 0.04299 | +0.07% | 0.37x |
| 6 | HYPE/USD | 75.420 | 72.16 | +0.18% | 0.97x |
| 7 | DRIFT/USD | 68.710 | 0.006482 | +0.78% | 0.56x |
| 8 | SUI/USD | 66.749 | 0.5592 | +0.18% | 1.19x |
| 9 | STRK/USD | 64.281 | 0.07907 | +0.37% | 0.95x |
| 10 | LINK/USD | 62.453 | 7.49923 | +0.10% | 32.03x |
| 11 | DOT/USD | 61.613 | 0.5396 | +0.04% | 17.04x |
| 12 | XRP/USD | 61.433 | 0.74563 | +0.14% | 2.15x |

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

- Persisted scans: 6163; predictions: 59847; observations: 3722219.
- Matured sampled outcomes across 1/6/24/48h: 186094; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53160135084 · **Generation:** 6163 · **Legacy run:** 53160135084
**Main quote time:** 2027-01-01T15:47:06.946305+00:00 · **Legacy report time:** 2027-01-01T15:47:56.412838+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.511 | 113.32 | +1.74% | 3.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.6818 | 91.96 | -0.54% | 0.82x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | ADA/USD ⭐ | 0.129219 | 80.44 | +0.29% | 1.04x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.10409 | 79.63 | +0.07% | 1.19x | STRONG 70/100 | HIGH 68/100 | Watch |
| 5 | LINK/USD | 7.49923 | 77.94 | +0.10% | 32.03x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | DOT/USD | 0.5396 | 76.80 | +0.04% | 17.04x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 72.16 | 76.01 | +0.18% | 0.97x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.74563 | 73.70 | +0.14% | 2.15x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | NIGHT/USD | 0.04299 | 70.87 | +0.07% | 0.37x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 10 | SUI/USD ⭐ | 0.5592 | 69.52 | +0.18% | 1.19x | STRONG 70/100 | HIGH 62/100 | Watch |
| 11 | DRIFT/USD | 0.006482 | 68.18 | +0.78% | 0.56x | MODERATE 59/100 | EXTREME 88/100 | Do nothing |
| 12 | STRK/USD | 0.07907 | 65.59 | +0.37% | 0.95x | MODERATE 58/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.641 | 100.00 | +1.74% | 3.74x | 7669 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.129319 | 91.24 | +0.29% | 1.04x | 14622 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | ONDO/USD | 0.13937 | 85.93 | +0.73% | 7.25x | 7647 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 4 | USELESS/USD ⭐ | 0.10409 | 77.58 | +0.07% | 1.19x | 4385 | MODERATE 69/100 | HIGH 68/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5594 | 72.07 | +0.18% | 1.19x | 6287 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, ADA/USD, USELESS/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

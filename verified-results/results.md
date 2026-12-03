# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T15:18:14.079229+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47136160691
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3b2f9f1e2f3c8939c77e6e674ddbd646bfbb106d (atomic ledger/results publication)
**Ledger generation:** 2876 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.545 | 100.094 | 84.541 | +5.57% | +2.22% | 1.44x | 0.6 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05001 | 93.751 | 77.975 | +4.89% | +0.79% | 2.18x | 12.0 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 3.4616 | 91.912 | 90.900 | +10.19% | +1.09% | 0.56x | 18.2 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | INJ/USD | 6.329 | 75.319 | 80.277 | +5.06% | +0.27% | 0.37x | 7.9 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PAXG/USD | 3743.72 | 70.802 | 75.601 | +3.15% | +0.15% | 0.45x | 2.9 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8437 | 66.270 | 72.304 | +8.78% | -0.31% | 0.55x | 26.1 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.04786 | 65.914 | 66.488 | +5.30% | +1.21% | 0.34x | 8.4 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.0514 | 65.647 | 61.774 | +2.84% | +0.63% | 1.07x | 3.9 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CT/USD | 0.1459 | 64.365 | 62.943 | +8.48% | +1.60% | 0.34x | 27.5 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | OP/USD | 0.07358 | 56.676 | 47.776 | +2.67% | +0.42% | 1.68x | 8.2 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | BAT/USD | 0.0748 | 54.228 | 62.070 | +5.61% | -0.33% | 0.38x | 18.7 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3741.5 | 53.723 | 60.173 | +3.01% | +0.23% | 0.24x | 1.6 | 2026-12-03T15:18:06.546269+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 90.900 | 3.4616 | +1.09% | 0.56x |
| 2 | PEARL/USD | 84.541 | 1.545 | +2.22% | 1.44x |
| 3 | INJ/USD | 80.277 | 6.329 | +0.27% | 0.37x |
| 4 | NIGHT/USD | 77.975 | 0.05001 | +0.79% | 2.18x |
| 5 | PAXG/USD | 75.601 | 3743.72 | +0.15% | 0.45x |
| 6 | TRUMP/USD | 72.304 | 0.8437 | -0.31% | 0.55x |
| 7 | XPL/USD | 66.488 | 0.04786 | +1.21% | 0.34x |
| 8 | CT/USD | 62.943 | 0.1459 | +1.60% | 0.34x |
| 9 | BAT/USD | 62.070 | 0.0748 | -0.33% | 0.38x |
| 10 | HBAR/USD | 61.774 | 0.0514 | +0.63% | 1.07x |
| 11 | XAUT/USD | 60.173 | 3741.5 | +0.23% | 0.24x |
| 12 | OP/USD | 47.776 | 0.07358 | +0.42% | 1.68x |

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

- Persisted scans: 2876; predictions: 26215; observations: 1744445.
- Matured sampled outcomes across 1/6/24/48h: 72841; gap abstentions: 27531. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47136160691 · **Generation:** 2876 · **Legacy run:** 47136160691
**Main quote time:** 2026-12-03T15:18:14.079229+00:00 · **Legacy report time:** 2026-12-03T15:18:51.540494+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.545 | 100.09 | +2.22% | 1.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05001 | 93.75 | +0.79% | 2.18x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NEAR/USD | 3.4616 | 91.91 | +1.09% | 0.56x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 4 | INJ/USD | 6.329 | 75.32 | +0.27% | 0.37x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | PAXG/USD | 3743.72 | 70.80 | +0.15% | 0.45x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRUMP/USD | 0.8437 | 66.27 | -0.31% | 0.55x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 7 | XPL/USD | 0.04786 | 65.91 | +1.21% | 0.34x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.0514 | 65.65 | +0.63% | 1.07x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | CT/USD | 0.1459 | 64.37 | +1.60% | 0.34x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 10 | OP/USD ⭐ | 0.07358 | 56.68 | +0.42% | 1.68x | STRONG 83/100 | HIGH 60/100 | Consider small entry |
| 11 | BAT/USD | 0.0748 | 54.23 | -0.33% | 0.38x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 12 | XAUT/USD | 3741.5 | 53.72 | +0.23% | 0.24x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05008 | 95.99 | +0.79% | 2.18x | 19335 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.5541 | 88.04 | +2.22% | 1.44x | 16541 | STRONG 94/100 | HIGH 61/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.05179 | 76.01 | +0.63% | 1.07x | 12878 | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | OP/USD ⭐ | 0.07407 | 68.10 | +0.42% | 1.68x | 2953 | STRONG 84/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PEARL/USD, NIGHT/USD, HBAR/USD, OP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

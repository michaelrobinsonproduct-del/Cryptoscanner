# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T16:29:45.107612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47150212610
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e0e97e0ddb086471c7ef053594a911152a2eee7d (atomic ledger/results publication)
**Ledger generation:** 2883 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05168 | 93.344 | 97.301 | +8.39% | +0.14% | 0.54x | 1.9 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | INJ/USD | 6.305 | 93.111 | 80.639 | +4.66% | -0.51% | 3.21x | 7.9 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.4522 | 89.224 | 98.118 | +9.89% | -0.65% | 0.43x | 3.8 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PAXG/USD | 3734.11 | 89.003 | 75.190 | +2.89% | -0.24% | 7.13x | 0.0 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 66.15 | 80.508 | 74.863 | +3.05% | -0.26% | 1.69x | 3.0 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CT/USD | 0.1449 | 80.174 | 63.039 | +7.73% | +0.76% | 2.33x | 27.6 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8463 | 73.539 | 82.825 | +9.12% | -2.58% | 1.36x | 5.9 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | SHX/USD | 0.003421 | 60.892 | 69.576 | +6.91% | -0.47% | 0.37x | 14.6 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.389e-06 | 59.028 | 59.772 | +1.10% | -0.59% | 1.22x | 5.9 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05164 | 58.697 | 66.137 | +3.32% | -0.96% | 0.74x | 5.8 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04789 | 58.682 | 67.122 | +5.37% | -0.93% | 0.62x | 8.3 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | MORPHO/USD | 1.62708 | 56.698 | 65.541 | +5.39% | -0.30% | 0.27x | 14.9 | 2026-12-03T16:29:36.435545+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 98.118 | 3.4522 | -0.65% | 0.43x |
| 2 | NIGHT/USD | 97.301 | 0.05168 | +0.14% | 0.54x |
| 3 | TRUMP/USD | 82.825 | 0.8463 | -2.58% | 1.36x |
| 4 | INJ/USD | 80.639 | 6.305 | -0.51% | 3.21x |
| 5 | PAXG/USD | 75.190 | 3734.11 | -0.24% | 7.13x |
| 6 | HYPE/USD | 74.863 | 66.15 | -0.26% | 1.69x |
| 7 | SHX/USD | 69.576 | 0.003421 | -0.47% | 0.37x |
| 8 | XPL/USD | 67.122 | 0.04789 | -0.93% | 0.62x |
| 9 | HBAR/USD | 66.137 | 0.05164 | -0.96% | 0.74x |
| 10 | MORPHO/USD | 65.541 | 1.62708 | -0.30% | 0.27x |
| 11 | CT/USD | 63.039 | 0.1449 | +0.76% | 2.33x |
| 12 | PEPE/USD | 59.772 | 3.389e-06 | -0.59% | 1.22x |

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

- Persisted scans: 2883; predictions: 26299; observations: 1748708.
- Matured sampled outcomes across 1/6/24/48h: 72941; gap abstentions: 27699. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47150212610 · **Generation:** 2883 · **Legacy run:** 47150212610
**Main quote time:** 2026-12-03T16:29:45.107612+00:00 · **Legacy report time:** 2026-12-03T16:30:37.896067+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05168 | 93.34 | +0.14% | 0.54x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | INJ/USD | 6.305 | 93.11 | -0.51% | 3.21x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 3.4522 | 89.22 | -0.65% | 0.43x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | PAXG/USD | 3734.11 | 89.00 | -0.24% | 7.13x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD ⭐ | 66.15 | 80.51 | -0.26% | 1.69x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | CT/USD ⭐ | 0.1449 | 80.17 | +0.76% | 2.33x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 7 | TRUMP/USD | 0.8463 | 73.54 | -2.58% | 1.36x | MODERATE 57/100 | HIGH 65/100 | Do nothing |
| 8 | SHX/USD | 0.003421 | 60.89 | -0.47% | 0.37x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 9 | PEPE/USD | 3.389e-06 | 59.03 | -0.59% | 1.22x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | HBAR/USD | 0.05164 | 58.70 | -0.96% | 0.74x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XPL/USD | 0.04789 | 58.68 | -0.93% | 0.62x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | MORPHO/USD | 1.62708 | 56.70 | -0.30% | 0.27x | WEAK 28/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.27 | 95.09 | +0.75% | 3.18x | 53287 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CT/USD ⭐ | 0.1449 | 79.53 | +0.14% | 3.18x | 3023 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** HYPE/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

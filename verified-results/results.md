# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T16:35:51.640662+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47542321367
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a91ed6c0149347939c56360edfb1fca3e1312799 (atomic ledger/results publication)
**Ledger generation:** 3144 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ASTER/USD | 0.37237 | 88.280 | 71.069 | +9.38% | +0.44% | 2.75x | 29.4 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | CT/USD | 0.1355 | 80.692 | 65.692 | +9.19% | +0.00% | 2.67x | 22.2 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XLM/USD | 0.104477 | 60.166 | 56.026 | +0.71% | -0.22% | 1.52x | 7.9 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 22.203 | 58.289 | 68.503 | +2.70% | -1.45% | 0.70x | 10.8 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | HBAR/USD | 0.04441 | 57.623 | 57.813 | +0.89% | +0.02% | 0.97x | 6.8 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TON/USD | 0.723 | 52.061 | 64.044 | +5.24% | -1.50% | 0.55x | 27.7 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 21/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | BILL/USD | 0.00327 | 49.043 | 44.539 | +2.83% | -0.34% | 1.62x | 15.3 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | UAI/USD | 0.02631 | 47.023 | 70.507 | +9.72% | -4.11% | 0.71x | 15.2 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 24/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | SKY/USD | 0.04065 | 45.118 | 40.847 | +1.62% | -0.83% | 1.84x | 12.3 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.8142 | 39.887 | 39.311 | +1.33% | +0.02% | 1.05x | 27.8 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | USELESS/USD | 0.06946 | 25.912 | 37.584 | +1.49% | -1.11% | 0.39x | 24.5 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 8/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | MEGA/USD | 0.03528 | 24.692 | 34.534 | +2.89% | -0.98% | 0.51x | 34.1 | 2026-12-05T16:35:45.909893+00:00 | Not calibrated | WEAK 7/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ASTER/USD | 71.069 | 0.37237 | +0.44% | 2.75x |
| 2 | UAI/USD | 70.507 | 0.02631 | -4.11% | 0.71x |
| 3 | VVV/USD | 68.503 | 22.203 | -1.45% | 0.70x |
| 4 | CT/USD | 65.692 | 0.1355 | +0.00% | 2.67x |
| 5 | TON/USD | 64.044 | 0.723 | -1.50% | 0.55x |
| 6 | HBAR/USD | 57.813 | 0.04441 | +0.02% | 0.97x |
| 7 | XLM/USD | 56.026 | 0.104477 | -0.22% | 1.52x |
| 8 | BILL/USD | 44.539 | 0.00327 | -0.34% | 1.62x |
| 9 | SKY/USD | 40.847 | 0.04065 | -0.83% | 1.84x |
| 10 | DGAI/USD | 39.311 | 0.8142 | +0.02% | 1.05x |
| 11 | USELESS/USD | 37.584 | 0.06946 | -1.11% | 0.39x |
| 12 | MEGA/USD | 34.534 | 0.03528 | -0.98% | 0.51x |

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

- Persisted scans: 3144; predictions: 28693; observations: 1906754.
- Matured sampled outcomes across 1/6/24/48h: 79573; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 423 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47542321367 · **Generation:** 3144 · **Legacy run:** 47542321367
**Main quote time:** 2026-12-05T16:35:51.640662+00:00 · **Legacy report time:** 2026-12-05T16:36:24.589229+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.37237 | 88.28 | +0.44% | 2.75x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | CT/USD | 0.1355 | 80.69 | +0.00% | 2.67x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | XLM/USD | 0.104477 | 60.17 | -0.22% | 1.52x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 22.203 | 58.29 | -1.45% | 0.70x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 5 | HBAR/USD | 0.04441 | 57.62 | +0.02% | 0.97x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | TON/USD | 0.723 | 52.06 | -1.50% | 0.55x | WEAK 21/100 | EXTREME 92/100 | Do nothing |
| 7 | BILL/USD | 0.00327 | 49.04 | -0.34% | 1.62x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 8 | UAI/USD | 0.02631 | 47.02 | -4.11% | 0.71x | WEAK 24/100 | EXTREME 91/100 | Do nothing |
| 9 | SKY/USD | 0.04065 | 45.12 | -0.83% | 1.84x | WEAK 38/100 | VERY_HIGH 72/100 | Watch |
| 10 | DGAI/USD | 0.8142 | 39.89 | +0.02% | 1.05x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 11 | USELESS/USD | 0.06946 | 25.91 | -1.11% | 0.39x | WEAK 8/100 | EXTREME 92/100 | Do nothing |
| 12 | MEGA/USD | 0.03528 | 24.69 | -0.98% | 0.51x | WEAK 7/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.37099 | 84.77 | +0.44% | 2.75x | 8630 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T09:39:31.699633+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46391825553
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8435484c273f7df5fc49ded236262e6f9bdcef63 (atomic ledger/results publication)
**Ledger generation:** 2427 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.48 | 73.439 | 59.117 | +0.91% | -0.14% | 2.60x | 4.5 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SKY/USD | 0.0487 | 70.452 | 57.923 | +3.95% | -0.27% | 2.39x | 6.2 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.522e-06 | 62.723 | 52.210 | +1.47% | -0.11% | 2.11x | 2.8 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.99 | 58.226 | 61.165 | +1.22% | -0.15% | 0.78x | 4.7 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.07653 | 57.087 | 66.099 | +5.91% | -1.41% | 0.81x | 19.7 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | RE/USD | 0.21407 | 53.655 | 64.507 | +7.87% | -1.86% | 0.84x | 23.3 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 22/100 | EXTREME 96/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.122572 | 49.634 | 48.594 | +0.46% | -0.05% | 1.13x | 1.9 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6387 | 45.943 | 40.703 | +1.27% | -0.33% | 1.69x | 1.6 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SPACE/USD | 0.005498 | 40.743 | 38.351 | +1.59% | +0.25% | 1.11x | 9.1 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 10 | AKT/USD | 0.4823 | 38.481 | 44.555 | +2.14% | -0.45% | 0.62x | 4.1 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | BAT/USD | 0.07405 | 20.341 | 31.321 | +0.71% | -0.43% | 0.12x | 9.5 | 2026-11-30T09:39:24.880415+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 66.099 | 0.07653 | -1.41% | 0.81x |
| 2 | RE/USD | 64.507 | 0.21407 | -1.86% | 0.84x |
| 3 | NEAR/USD | 61.165 | 2.99 | -0.15% | 0.78x |
| 4 | HYPE/USD | 59.117 | 66.48 | -0.14% | 2.60x |
| 5 | SKY/USD | 57.923 | 0.0487 | -0.27% | 2.39x |
| 6 | PEPE/USD | 52.210 | 3.522e-06 | -0.11% | 2.11x |
| 7 | XLM/USD | 48.594 | 0.122572 | -0.05% | 1.13x |
| 8 | AKT/USD | 44.555 | 0.4823 | -0.45% | 0.62x |
| 9 | DOT/USD | 40.703 | 0.6387 | -0.33% | 1.69x |
| 10 | SPACE/USD | 38.351 | 0.005498 | +0.25% | 1.11x |
| 11 | BAT/USD | 31.321 | 0.07405 | -0.43% | 0.12x |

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

- Persisted scans: 2427; predictions: 21470; observations: 1470455.
- Matured sampled outcomes across 1/6/24/48h: 55386; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46391825553 · **Generation:** 2427 · **Legacy run:** 46391825553
**Main quote time:** 2026-11-30T09:39:31.699633+00:00 · **Legacy report time:** 2026-11-30T09:40:35.422693+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.48 | 73.44 | -0.14% | 2.60x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | SKY/USD | 0.0487 | 70.45 | -0.27% | 2.39x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.522e-06 | 62.72 | -0.11% | 2.11x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.99 | 58.23 | -0.15% | 0.78x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | USELESS/USD ⭐ | 0.07653 | 57.09 | -1.41% | 0.81x | WEAK 39/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | RE/USD | 0.21407 | 53.66 | -1.86% | 0.84x | WEAK 22/100 | EXTREME 96/100 | Do nothing |
| 7 | XLM/USD ⭐ | 0.122572 | 49.63 | -0.05% | 1.13x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | DOT/USD | 0.6387 | 45.94 | -0.33% | 1.69x | WEAK 43/100 | HIGH 66/100 | Watch |
| 9 | SPACE/USD | 0.005498 | 40.74 | +0.25% | 1.11x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 10 | AKT/USD | 0.4823 | 38.48 | -0.45% | 0.62x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 11 | BAT/USD | 0.07405 | 20.34 | -0.43% | 0.12x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07653 | 75.54 | +1.10% | 1.80x | 2196 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9893 | 68.33 | +0.15% | 2.57x | 13037 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.48 | 61.08 | +0.17% | 1.17x | 22719 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.523e-06 | 58.51 | +0.31% | 2.48x | 7497 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | XLM/USD ⭐ | 0.122578 | 52.95 | +0.10% | 1.16x | 8457 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, PEPE/USD, NEAR/USD, USELESS/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T11:04:45.311645+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52735867253
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a2e7a1e9040780527ded5e3c29a1b0c89bb9d92 (atomic ledger/results publication)
**Ledger generation:** 5932 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12227 | 111.073 | 96.319 | +7.59% | +0.54% | 2.20x | 7.4 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.4312 | 99.090 | 96.292 | +6.66% | +1.72% | 0.42x | 7.4 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 941.1 | 98.284 | 97.395 | +8.82% | +0.18% | 1.00x | 5.2 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.09847 | 93.705 | 96.318 | +9.92% | +0.64% | 0.42x | 5.1 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1265 | 93.059 | 74.862 | +8.30% | +0.64% | 2.82x | 15.8 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | NIGHT/USD | 0.04434 | 92.495 | 98.874 | +8.65% | +0.32% | 0.20x | 2.3 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003569 | 87.559 | 93.058 | +8.91% | -0.20% | 0.55x | 8.4 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DASH/USD | 31.77 | 86.476 | 81.309 | +8.79% | +0.65% | 1.19x | 17.3 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5606 | 78.626 | 60.845 | +2.22% | +0.56% | 4.12x | 1.8 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ETH/USD | 1577.43 | 76.650 | 73.760 | +2.68% | +0.24% | 1.17x | 0.1 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DOT/USD | 0.543 | 70.602 | 67.658 | +4.77% | +0.52% | 1.03x | 1.8 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02524 | 69.490 | 71.964 | +6.68% | +0.60% | 0.45x | 7.9 | 2026-12-30T11:04:37.447596+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.874 | 0.04434 | +0.32% | 0.20x |
| 2 | ZEC/USD | 97.395 | 941.1 | +0.18% | 1.00x |
| 3 | ALGO/USD | 96.319 | 0.12227 | +0.54% | 2.20x |
| 4 | CC/USD | 96.318 | 0.09847 | +0.64% | 0.42x |
| 5 | NEAR/USD | 96.292 | 2.4312 | +1.72% | 0.42x |
| 6 | PENGU/USD | 93.058 | 0.003569 | -0.20% | 0.55x |
| 7 | DASH/USD | 81.309 | 31.77 | +0.65% | 1.19x |
| 8 | ENA/USD | 74.862 | 0.1265 | +0.64% | 2.82x |
| 9 | ETH/USD | 73.760 | 1577.43 | +0.24% | 1.17x |
| 10 | XPL/USD | 71.964 | 0.02524 | +0.60% | 0.45x |
| 11 | DOT/USD | 67.658 | 0.543 | +0.52% | 1.03x |
| 12 | SUI/USD | 60.845 | 0.5606 | +0.56% | 4.12x |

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

- Persisted scans: 5932; predictions: 57214; observations: 3582407.
- Matured sampled outcomes across 1/6/24/48h: 174405; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52735867253 · **Generation:** 5932 · **Legacy run:** 52735867253
**Main quote time:** 2026-12-30T11:04:45.311645+00:00 · **Legacy report time:** 2026-12-30T11:05:29.872487+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12227 | 111.07 | +0.54% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4312 | 99.09 | +1.72% | 0.42x | STRONG 90/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 941.1 | 98.28 | +0.18% | 1.00x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.09847 | 93.70 | +0.64% | 0.42x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1265 | 93.06 | +0.64% | 2.82x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | NIGHT/USD | 0.04434 | 92.49 | +0.32% | 0.20x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | PENGU/USD | 0.003569 | 87.56 | -0.20% | 0.55x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | DASH/USD ⭐ | 31.77 | 86.48 | +0.65% | 1.19x | STRONG 83/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.5606 | 78.63 | +0.56% | 4.12x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 10 | ETH/USD ⭐ | 1577.43 | 76.65 | +0.24% | 1.17x | STRONG 83/100 | HIGH 62/100 | Watch |
| 11 | DOT/USD ⭐ | 0.543 | 70.60 | +0.52% | 1.03x | STRONG 80/100 | HIGH 67/100 | Watch |
| 12 | XPL/USD | 0.02524 | 69.49 | +0.60% | 0.45x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1221 | 95.45 | +0.82% | 5.19x | 13864 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4268 | 91.27 | +1.82% | 1.20x | 20685 | STRONG 86/100 | HIGH 68/100 | Watch |
| 3 | DOT/USD ⭐ | 0.543 | 90.66 | +0.41% | 2.25x | 8159 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | DASH/USD ⭐ | 31.694 | 88.75 | +1.30% | 2.54x | 4083 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1577.94 | 88.56 | +0.12% | 1.93x | 38902 | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1266 | 86.02 | +1.12% | 7.01x | 3678 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 7 | USELESS/USD | 0.11205 | 77.15 | +0.84% | 1.19x | 3051 | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ALGO/USD, NEAR/USD, ENA/USD, DASH/USD, ETH/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

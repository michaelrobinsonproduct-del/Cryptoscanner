# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T15:22:04.170942+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52549954212
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 84f501060a1aea578e327130dc5985765a947842 (atomic ledger/results publication)
**Ledger generation:** 5818 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09543 | 110.021 | 86.177 | +7.83% | +1.77% | 3.92x | 11.5 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.05941 | 99.163 | 81.262 | +9.01% | +3.77% | 0.91x | 11.8 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003502 | 86.547 | 78.495 | +10.44% | +0.52% | 1.55x | 8.6 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | FIL/USD | 0.4438 | 68.421 | 68.685 | +5.97% | -0.04% | 1.00x | 9.0 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | CAP/USD | 0.103894 | 63.174 | 62.027 | +4.11% | +0.64% | 0.80x | 0.7 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEC/USD | 834.28 | 59.590 | 67.740 | +2.11% | +0.05% | 0.16x | 4.1 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.227 | 57.272 | 59.349 | +0.94% | -0.03% | 0.81x | 4.5 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.285981 | 54.438 | 39.911 | +0.59% | -0.09% | 4.97x | 3.1 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 37.413 | 52.985 | 63.741 | +1.90% | -0.85% | 0.35x | 9.1 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.10828 | 50.084 | 52.321 | +1.57% | +0.34% | 0.60x | 9.2 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PROS/USD | 0.5775 | 47.607 | 47.474 | +2.50% | -0.05% | 1.04x | 1.7 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | XMR/USD | 394.84 | 40.402 | 45.234 | +0.41% | -0.47% | 0.75x | 8.6 | 2026-12-29T15:21:55.005900+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 86.177 | 0.09543 | +1.77% | 3.92x |
| 2 | STRK/USD | 81.262 | 0.05941 | +3.77% | 0.91x |
| 3 | PENGU/USD | 78.495 | 0.003502 | +0.52% | 1.55x |
| 4 | FIL/USD | 68.685 | 0.4438 | -0.04% | 1.00x |
| 5 | ZEC/USD | 67.740 | 834.28 | +0.05% | 0.16x |
| 6 | VVV/USD | 63.741 | 37.413 | -0.85% | 0.35x |
| 7 | CAP/USD | 62.027 | 0.103894 | +0.64% | 0.80x |
| 8 | NEAR/USD | 59.349 | 2.227 | -0.03% | 0.81x |
| 9 | ALGO/USD | 52.321 | 0.10828 | +0.34% | 0.60x |
| 10 | PROS/USD | 47.474 | 0.5775 | -0.05% | 1.04x |
| 11 | XMR/USD | 45.234 | 394.84 | -0.47% | 0.75x |
| 12 | TRX/USD | 39.911 | 0.285981 | -0.09% | 4.97x |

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

- Persisted scans: 5818; predictions: 55887; observations: 3513503.
- Matured sampled outcomes across 1/6/24/48h: 170118; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52549954212 · **Generation:** 5818 · **Legacy run:** 52549954212
**Main quote time:** 2026-12-29T15:22:04.170942+00:00 · **Legacy report time:** 2026-12-29T15:22:48.254305+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09543 | 110.02 | +1.77% | 3.92x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD | 0.05941 | 99.16 | +3.77% | 0.91x | STRONG 75/100 | VERY_HIGH 78/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003502 | 86.55 | +0.52% | 1.55x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | FIL/USD | 0.4438 | 68.42 | -0.04% | 1.00x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 5 | CAP/USD | 0.103894 | 63.17 | +0.64% | 0.80x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 6 | ZEC/USD | 834.28 | 59.59 | +0.05% | 0.16x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.227 | 57.27 | -0.03% | 0.81x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | TRX/USD | 0.285981 | 54.44 | -0.09% | 4.97x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 37.413 | 52.99 | -0.85% | 0.35x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ALGO/USD | 0.10828 | 50.08 | +0.34% | 0.60x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | PROS/USD | 0.5775 | 47.61 | -0.05% | 1.04x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | XMR/USD | 394.84 | 40.40 | -0.47% | 0.75x | WEAK 25/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09529 | 95.85 | +1.77% | 3.92x | 13848 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003495 | 78.41 | +0.52% | 1.55x | 5283 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 3 | GBP/USD | 1.27909 | 55.71 | +0.05% | 1.68x | 20387 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

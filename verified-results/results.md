# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T11:46:16.202171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52957939974
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 441afdfad3a55b1370ebdc14b16962d096e1cce2 (atomic ledger/results publication)
**Ledger generation:** 6047 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10645 | 102.258 | 99.530 | +9.37% | +0.57% | 0.99x | 0.9 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | DASH/USD | 36.196 | 99.058 | 89.488 | +5.79% | +0.11% | 1.90x | 8.0 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.548 | 97.772 | 84.142 | +5.90% | -0.27% | 5.73x | 7.9 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 1059.7 | 94.158 | 98.254 | +8.87% | +0.38% | 0.40x | 3.5 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 71.57 | 92.835 | 98.603 | +8.16% | +0.18% | 0.33x | 2.8 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 41.52 | 78.312 | 77.501 | +3.39% | +0.75% | 0.70x | 2.4 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DRV/USD | 0.32859 | 77.900 | 73.264 | +5.69% | +0.64% | 1.14x | 1.5 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003641 | 75.998 | 79.691 | +4.57% | +0.86% | 0.20x | 5.5 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0478984 | 73.170 | 66.609 | +1.84% | +0.40% | 1.46x | 0.7 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.651 | 73.158 | 78.268 | +4.00% | +0.41% | 0.28x | 9.4 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ACU/USD | 0.1111 | 73.138 | 71.945 | +5.71% | +1.47% | 0.39x | 9.0 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ETH/USD | 1639.65 | 71.171 | 74.459 | +2.83% | +0.17% | 0.59x | 0.7 | 2026-12-31T11:46:09.986225+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.530 | 0.10645 | +0.57% | 0.99x |
| 2 | HYPE/USD | 98.603 | 71.57 | +0.18% | 0.33x |
| 3 | ZEC/USD | 98.254 | 1059.7 | +0.38% | 0.40x |
| 4 | DASH/USD | 89.488 | 36.196 | +0.11% | 1.90x |
| 5 | LIGHTER/USD | 84.142 | 2.548 | -0.27% | 5.73x |
| 6 | PUMP/USD | 79.691 | 0.003641 | +0.86% | 0.20x |
| 7 | NEAR/USD | 78.268 | 2.651 | +0.41% | 0.28x |
| 8 | LTC/USD | 77.501 | 41.52 | +0.75% | 0.70x |
| 9 | ETH/USD | 74.459 | 1639.65 | +0.17% | 0.59x |
| 10 | DRV/USD | 73.264 | 0.32859 | +0.64% | 1.14x |
| 11 | ACU/USD | 71.945 | 0.1111 | +1.47% | 0.39x |
| 12 | XDG/USD | 66.609 | 0.0478984 | +0.40% | 1.46x |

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

- Persisted scans: 6047; predictions: 58584; observations: 3651977.
- Matured sampled outcomes across 1/6/24/48h: 180136; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1247 (sampled only; not a success-rate estimate).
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

**Writer:** 52957939974 · **Generation:** 6047 · **Legacy run:** 52957939974
**Main quote time:** 2026-12-31T11:46:16.202171+00:00 · **Legacy report time:** 2026-12-31T11:47:05.191839+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10645 | 102.26 | +0.57% | 0.99x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | DASH/USD ⭐ | 36.196 | 99.06 | +0.11% | 1.90x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | LIGHTER/USD | 2.548 | 97.77 | -0.27% | 5.73x | STRONG 79/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 1059.7 | 94.16 | +0.38% | 0.40x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 71.57 | 92.83 | +0.18% | 0.33x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 41.52 | 78.31 | +0.75% | 0.70x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | DRV/USD ⭐ | 0.32859 | 77.90 | +0.64% | 1.14x | STRONG 84/100 | HIGH 67/100 | Watch |
| 8 | PUMP/USD | 0.003641 | 76.00 | +0.86% | 0.20x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0478984 | 73.17 | +0.40% | 1.46x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.651 | 73.16 | +0.41% | 0.28x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | ACU/USD | 0.1111 | 73.14 | +1.47% | 0.39x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 12 | ETH/USD | 1639.65 | 71.17 | +0.17% | 0.59x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.196 | 87.70 | +0.11% | 1.90x | 6943 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 117.86 | 86.00 | +1.02% | 4.93x | 3712 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | DRV/USD ⭐ | 0.32859 | 82.44 | +0.64% | 1.14x | 2097 | STRONG 86/100 | HIGH 67/100 | Watch |
| 4 | TIA/USD | 0.2558 | 79.99 | +0.83% | 1.30x | 2495 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DASH/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

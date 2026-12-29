# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:27:10.134223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52539833284
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 829902e066cb688ef8f12eca552f2ecbce7266c8 (atomic ledger/results publication)
**Ledger generation:** 5813 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09438 | 92.810 | 89.447 | +6.64% | +0.83% | 0.92x | 3.2 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003464 | 83.981 | 68.441 | +9.24% | +2.46% | 1.32x | 26.1 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | VVV/USD | 38.377 | 82.440 | 82.754 | +4.52% | +0.09% | 0.92x | 7.8 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ZEC/USD | 826.32 | 77.242 | 61.507 | +1.14% | +0.15% | 4.20x | 2.9 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10813 | 67.645 | 51.253 | +1.43% | +0.28% | 3.19x | 9.3 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2306 | 58.119 | 60.275 | +1.11% | +0.05% | 0.76x | 4.9 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.286369 | 56.765 | 41.748 | +0.73% | +0.00% | 4.81x | 1.5 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CAP/USD | 0.103378 | 56.110 | 54.284 | +3.60% | +0.66% | 0.85x | 11.5 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | STRK/USD | 0.05748 | 51.624 | 61.900 | +5.47% | -0.70% | 0.32x | 34.9 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | XMR/USD | 395.37 | 42.266 | 45.581 | +0.55% | -0.08% | 0.71x | 7.8 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AKT/USD | 0.3502 | 42.096 | 27.382 | +0.49% | -0.06% | 37.43x | 14.3 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | ICP/USD | 1.414 | 34.837 | 32.341 | +0.43% | +0.07% | 1.21x | 7.1 | 2026-12-29T14:27:01.314492+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.447 | 0.09438 | +0.83% | 0.92x |
| 2 | VVV/USD | 82.754 | 38.377 | +0.09% | 0.92x |
| 3 | PENGU/USD | 68.441 | 0.003464 | +2.46% | 1.32x |
| 4 | STRK/USD | 61.900 | 0.05748 | -0.70% | 0.32x |
| 5 | ZEC/USD | 61.507 | 826.32 | +0.15% | 4.20x |
| 6 | NEAR/USD | 60.275 | 2.2306 | +0.05% | 0.76x |
| 7 | CAP/USD | 54.284 | 0.103378 | +0.66% | 0.85x |
| 8 | ALGO/USD | 51.253 | 0.10813 | +0.28% | 3.19x |
| 9 | XMR/USD | 45.581 | 395.37 | -0.08% | 0.71x |
| 10 | TRX/USD | 41.748 | 0.286369 | +0.00% | 4.81x |
| 11 | ICP/USD | 32.341 | 1.414 | +0.07% | 1.21x |
| 12 | AKT/USD | 27.382 | 0.3502 | -0.06% | 37.43x |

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

- Persisted scans: 5813; predictions: 55832; observations: 3510481.
- Matured sampled outcomes across 1/6/24/48h: 169932; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52539833284 · **Generation:** 5813 · **Legacy run:** 52539833284
**Main quote time:** 2026-12-29T14:27:10.134223+00:00 · **Legacy report time:** 2026-12-29T14:27:46.087176+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09438 | 92.81 | +0.83% | 0.92x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003464 | 83.98 | +2.46% | 1.32x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 3 | VVV/USD | 38.377 | 82.44 | +0.09% | 0.92x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 4 | ZEC/USD ⭐ | 826.32 | 77.24 | +0.15% | 4.20x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | ALGO/USD | 0.10813 | 67.65 | +0.28% | 3.19x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.2306 | 58.12 | +0.05% | 0.76x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.286369 | 56.77 | +0.00% | 4.81x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | CAP/USD | 0.103378 | 56.11 | +0.66% | 0.85x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 9 | STRK/USD | 0.05748 | 51.62 | -0.70% | 0.32x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 10 | XMR/USD | 395.37 | 42.27 | -0.08% | 0.71x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AKT/USD | 0.3502 | 42.10 | -0.06% | 37.43x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 12 | ICP/USD | 1.414 | 34.84 | +0.07% | 1.21x | WEAK 42/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003473 | 82.59 | +2.46% | 1.32x | 4557 | STRONG 91/100 | HIGH 66/100 | Watch |
| 2 | ZEC/USD ⭐ | 826.67 | 62.50 | +0.15% | 4.20x | 23129 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

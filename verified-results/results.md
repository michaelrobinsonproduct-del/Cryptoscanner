# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T14:02:47.232318+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50069043227
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 053be613f1ae1213941ae28c4415adb21f6f89dc (atomic ledger/results publication)
**Ledger generation:** 4497 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5585 | 110.572 | 95.190 | +6.00% | +0.16% | 2.46x | 3.6 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1138 | 105.562 | 92.529 | +11.24% | -0.18% | 2.39x | 8.8 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03473 | 104.299 | 92.372 | +6.83% | +0.17% | 2.11x | 11.5 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.48441 | 94.502 | 97.237 | +7.60% | +0.28% | 0.59x | 5.5 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ETH/USD | 1442.68 | 92.268 | 97.201 | +6.17% | +0.57% | 0.22x | 2.0 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ADA/USD | 0.127665 | 92.139 | 93.509 | +5.99% | -0.39% | 1.06x | 6.8 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 56.85 | 91.290 | 88.143 | +4.99% | +0.25% | 1.19x | 3.5 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 360.69 | 91.111 | 86.195 | +4.98% | +0.46% | 1.26x | 5.0 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.6 | 89.885 | 76.169 | +3.24% | +0.97% | 1.89x | 3.1 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | TAO/USD | 159.9512 | 89.806 | 92.594 | +5.78% | -0.02% | 0.73x | 5.7 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0458273 | 87.014 | 71.702 | +4.10% | +0.06% | 4.95x | 3.6 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | VVV/USD | 26.284 | 83.137 | 90.531 | +6.31% | +0.13% | 0.20x | 0.8 | 2026-12-17T14:02:38.799646+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.237 | 7.48441 | +0.28% | 0.59x |
| 2 | ETH/USD | 97.201 | 1442.68 | +0.57% | 0.22x |
| 3 | SUI/USD | 95.190 | 0.5585 | +0.16% | 2.46x |
| 4 | ADA/USD | 93.509 | 0.127665 | -0.39% | 1.06x |
| 5 | TAO/USD | 92.594 | 159.9512 | -0.02% | 0.73x |
| 6 | ENA/USD | 92.529 | 0.1138 | -0.18% | 2.39x |
| 7 | NIGHT/USD | 92.372 | 0.03473 | +0.17% | 2.11x |
| 8 | VVV/USD | 90.531 | 26.284 | +0.13% | 0.20x |
| 9 | SOL/USD | 88.143 | 56.85 | +0.25% | 1.19x |
| 10 | XMR/USD | 86.195 | 360.69 | +0.46% | 1.26x |
| 11 | HYPE/USD | 76.169 | 65.6 | +0.97% | 1.89x |
| 12 | XDG/USD | 71.702 | 0.0458273 | +0.06% | 4.95x |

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

- Persisted scans: 4497; predictions: 43836; observations: 2718249.
- Matured sampled outcomes across 1/6/24/48h: 129627; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50069043227 · **Generation:** 4497 · **Legacy run:** 50069043227
**Main quote time:** 2026-12-17T14:02:47.232318+00:00 · **Legacy report time:** 2026-12-17T14:03:21.615857+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5585 | 110.57 | +0.16% | 2.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.1138 | 105.56 | -0.18% | 2.39x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03473 | 104.30 | +0.17% | 2.11x | STRONG 100/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.48441 | 94.50 | +0.28% | 0.59x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | ETH/USD | 1442.68 | 92.27 | +0.57% | 0.22x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | ADA/USD | 0.127665 | 92.14 | -0.39% | 1.06x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD ⭐ | 56.85 | 91.29 | +0.25% | 1.19x | STRONG 91/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD ⭐ | 360.69 | 91.11 | +0.46% | 1.26x | STRONG 91/100 | HIGH 55/100 | Watch |
| 9 | HYPE/USD ⭐ | 65.6 | 89.88 | +0.97% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD | 159.9512 | 89.81 | -0.02% | 0.73x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0458273 | 87.01 | +0.06% | 4.95x | STRONG 99/100 | HIGH 55/100 | Watch |
| 12 | VVV/USD | 26.284 | 83.14 | +0.13% | 0.20x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5587 | 100.00 | +0.16% | 2.46x | 7921 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 56.86 | 97.99 | +0.25% | 1.19x | 31477 | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0457474 | 95.63 | +0.06% | 4.95x | 9596 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 360.69 | 90.62 | +0.46% | 1.26x | 10855 | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 65.49 | 89.17 | +0.97% | 1.89x | 14958 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD ⭐ | 0.03471 | 88.81 | +0.17% | 2.11x | 22627 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, NIGHT/USD, SOL/USD, XMR/USD, HYPE/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

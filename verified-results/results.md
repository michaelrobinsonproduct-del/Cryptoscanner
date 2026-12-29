# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T09:18:49.158859+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52489024788
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 00bdc9f2fa3df4de7a32b7cdb64cfba68b1a9bc7 (atomic ledger/results publication)
**Ledger generation:** 5782 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3164 | 80.993 | 67.482 | +7.51% | +0.36% | 2.17x | 19.0 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ZAMA/USD | 0.0301 | 73.267 | 57.435 | +4.01% | +0.17% | 22.77x | 3.3 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 3 | VVV/USD | 38.362 | 69.861 | 76.835 | +4.48% | -0.13% | 0.37x | 19.1 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | KMNO/USD | 0.01885 | 65.029 | 70.951 | +7.29% | -0.69% | 0.75x | 10.6 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10888 | 60.433 | 54.656 | +2.13% | +0.06% | 1.55x | 11.0 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AKE/USD | 0.00040718 | 58.330 | 60.623 | +9.52% | -0.88% | 1.21x | 32.9 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 29/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.08995 | 53.843 | 53.714 | +1.64% | +1.02% | 0.50x | 1.1 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6839 | 51.519 | 48.186 | +1.01% | +0.21% | 1.23x | 2.8 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2242 | 50.268 | 59.362 | +0.82% | -0.23% | 0.21x | 2.7 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TEL/USD | 0.001271 | 48.898 | 62.092 | +4.95% | -1.84% | 0.60x | 7.9 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.62078 | 48.042 | 43.932 | +0.52% | -0.06% | 1.44x | 3.3 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5585 | 47.333 | 53.759 | +0.45% | +0.09% | 0.31x | 3.6 | 2026-12-29T09:18:40.511300+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.835 | 38.362 | -0.13% | 0.37x |
| 2 | KMNO/USD | 70.951 | 0.01885 | -0.69% | 0.75x |
| 3 | GRASS/USD | 67.482 | 0.3164 | +0.36% | 2.17x |
| 4 | TEL/USD | 62.092 | 0.001271 | -1.84% | 0.60x |
| 5 | AKE/USD | 60.623 | 0.00040718 | -0.88% | 1.21x |
| 6 | NEAR/USD | 59.362 | 2.2242 | -0.23% | 0.21x |
| 7 | ZAMA/USD | 57.435 | 0.0301 | +0.17% | 22.77x |
| 8 | ALGO/USD | 54.656 | 0.10888 | +0.06% | 1.55x |
| 9 | SUI/USD | 53.759 | 0.5585 | +0.09% | 0.31x |
| 10 | CC/USD | 53.714 | 0.08995 | +1.02% | 0.50x |
| 11 | UNI/USD | 48.186 | 4.6839 | +0.21% | 1.23x |
| 12 | LINK/USD | 43.932 | 7.62078 | -0.06% | 1.44x |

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

- Persisted scans: 5782; predictions: 55476; observations: 3491730.
- Matured sampled outcomes across 1/6/24/48h: 168909; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52489024788 · **Generation:** 5782 · **Legacy run:** 52489024788
**Main quote time:** 2026-12-29T09:18:49.158859+00:00 · **Legacy report time:** 2026-12-29T09:19:16.762490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3164 | 80.99 | +0.36% | 2.17x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ZAMA/USD ⭐ | 0.0301 | 73.27 | +0.17% | 22.77x | STRONG 92/100 | HIGH 67/100 | Watch |
| 3 | VVV/USD | 38.362 | 69.86 | -0.13% | 0.37x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 4 | KMNO/USD | 0.01885 | 65.03 | -0.69% | 0.75x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 5 | ALGO/USD ⭐ | 0.10888 | 60.43 | +0.06% | 1.55x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | AKE/USD | 0.00040718 | 58.33 | -0.88% | 1.21x | WEAK 29/100 | EXTREME 85/100 | Do nothing |
| 7 | CC/USD | 0.08995 | 53.84 | +1.02% | 0.50x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD ⭐ | 4.6839 | 51.52 | +0.21% | 1.23x | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.2242 | 50.27 | -0.23% | 0.21x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TEL/USD | 0.001271 | 48.90 | -1.84% | 0.60x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 11 | LINK/USD | 7.62078 | 48.04 | -0.06% | 1.44x | WEAK 44/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5585 | 47.33 | +0.09% | 0.31x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03011 | 78.24 | +0.17% | 22.77x | 1531 | STRONG 94/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.1091 | 71.07 | +0.06% | 1.55x | 7511 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3126 | 64.02 | +0.36% | 2.17x | 1089 | STRONG 82/100 | VERY_HIGH 82/100 | Watch |
| 4 | UNI/USD ⭐ | 4.6758 | 55.58 | +0.21% | 1.23x | 6011 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** GRASS/USD, ZAMA/USD, ALGO/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T21:22:25.209821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48877134764
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6f47ade8a4e2e913838705b427a080af89140ef2 (atomic ledger/results publication)
**Ledger generation:** 3833 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.59 | 108.031 | 97.407 | +7.11% | -0.08% | 2.10x | 5.2 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12294 | 86.546 | 86.138 | +4.81% | +0.36% | 0.86x | 1.7 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1177 | 82.804 | 71.824 | +11.46% | +0.68% | 1.76x | 8.5 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | GRASS/USD | 0.3313 | 78.884 | 73.646 | +9.02% | +2.35% | 0.35x | 21.1 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025724 | 72.639 | 72.775 | +10.83% | +0.38% | 0.80x | 6.6 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10037 | 69.197 | 75.635 | +3.95% | +0.37% | 0.17x | 14.0 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ADA/USD | 0.125525 | 68.470 | 51.321 | +1.00% | +0.43% | 3.98x | 4.5 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BCH/USD | 190.15 | 66.477 | 66.192 | +4.63% | +0.53% | 0.76x | 6.8 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0471023 | 60.030 | 52.999 | +0.44% | +0.45% | 1.48x | 1.1 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5773 | 58.557 | 61.983 | +1.25% | +0.61% | 0.35x | 3.5 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3704 | 57.361 | 41.725 | +1.28% | +0.13% | 2.86x | 0.3 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 12 | BNB/USD | 444.46 | 56.893 | 42.314 | +0.93% | +0.23% | 2.35x | 1.8 | 2026-12-11T21:22:17.243089+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.407 | 38.59 | -0.08% | 2.10x |
| 2 | XLM/USD | 86.138 | 0.12294 | +0.36% | 0.86x |
| 3 | ALGO/USD | 75.635 | 0.10037 | +0.37% | 0.17x |
| 4 | GRASS/USD | 73.646 | 0.3313 | +2.35% | 0.35x |
| 5 | SENT/USD | 72.775 | 0.025724 | +0.38% | 0.80x |
| 6 | PONS/USD | 71.824 | 0.1177 | +0.68% | 1.76x |
| 7 | BCH/USD | 66.192 | 190.15 | +0.53% | 0.76x |
| 8 | SUI/USD | 61.983 | 0.5773 | +0.61% | 0.35x |
| 9 | XDG/USD | 52.999 | 0.0471023 | +0.45% | 1.48x |
| 10 | ADA/USD | 51.321 | 0.125525 | +0.43% | 3.98x |
| 11 | BNB/USD | 42.314 | 444.46 | +0.23% | 2.35x |
| 12 | XAUT/USD | 41.725 | 3704 | +0.13% | 2.86x |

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

- Persisted scans: 3833; predictions: 36247; observations: 2319926.
- Matured sampled outcomes across 1/6/24/48h: 104183; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 741 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48877134764 · **Generation:** 3833 · **Legacy run:** 48877134764
**Main quote time:** 2026-12-11T21:22:25.209821+00:00 · **Legacy report time:** 2026-12-11T21:23:15.459614+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.59 | 108.03 | -0.08% | 2.10x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.12294 | 86.55 | +0.36% | 0.86x | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1177 | 82.80 | +0.68% | 1.76x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 4 | GRASS/USD | 0.3313 | 78.88 | +2.35% | 0.35x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 5 | SENT/USD | 0.025724 | 72.64 | +0.38% | 0.80x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 6 | ALGO/USD | 0.10037 | 69.20 | +0.37% | 0.17x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 7 | ADA/USD | 0.125525 | 68.47 | +0.43% | 3.98x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | BCH/USD | 190.15 | 66.48 | +0.53% | 0.76x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0471023 | 60.03 | +0.45% | 1.48x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5773 | 58.56 | +0.61% | 0.35x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3704 | 57.36 | +0.13% | 2.86x | STRONG 74/100 | HIGH 60/100 | Watch |
| 12 | BNB/USD | 444.46 | 56.89 | +0.23% | 2.35x | STRONG 83/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1175 | 75.72 | +0.68% | 1.76x | 3692 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

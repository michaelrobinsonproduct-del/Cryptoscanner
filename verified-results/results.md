# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T23:05:12.399329+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48893947022
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5055b18a85062cd6f8794f34edb98c1b3ed4984a (atomic ledger/results publication)
**Ledger generation:** 3841 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39 | 94.511 | 97.435 | +8.24% | -0.03% | 0.72x | 5.1 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XPL/USD | 0.02541 | 93.653 | 74.167 | +7.94% | +1.56% | 2.17x | 7.9 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.1232 | 90.593 | 87.962 | +5.04% | -0.05% | 1.29x | 2.4 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10181 | 86.722 | 87.164 | +5.44% | +0.62% | 0.64x | 11.8 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BCH/USD | 190.3 | 78.743 | 67.598 | +4.72% | -0.18% | 2.20x | 5.3 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PAXG/USD | 3702.43 | 66.785 | 51.705 | +1.48% | +0.02% | 4.06x | 0.0 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.047107 | 66.391 | 52.008 | +0.45% | -0.12% | 3.61x | 0.0 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 145.03 | 66.201 | 52.916 | +0.25% | -0.34% | 4.27x | 2.6 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BILL/USD | 0.003889 | 62.515 | 65.535 | +5.68% | -0.49% | 0.94x | 10.3 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | SENT/USD | 0.025731 | 62.229 | 72.121 | +10.86% | -0.34% | 0.18x | 7.8 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5742 | 48.770 | 57.835 | +0.70% | -0.23% | 0.21x | 1.7 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 443.68 | 43.575 | 40.765 | +0.76% | -0.08% | 1.32x | 1.6 | 2026-12-11T23:05:06.384115+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.435 | 39 | -0.03% | 0.72x |
| 2 | XLM/USD | 87.962 | 0.1232 | -0.05% | 1.29x |
| 3 | ALGO/USD | 87.164 | 0.10181 | +0.62% | 0.64x |
| 4 | XPL/USD | 74.167 | 0.02541 | +1.56% | 2.17x |
| 5 | SENT/USD | 72.121 | 0.025731 | -0.34% | 0.18x |
| 6 | BCH/USD | 67.598 | 190.3 | -0.18% | 2.20x |
| 7 | BILL/USD | 65.535 | 0.003889 | -0.49% | 0.94x |
| 8 | SUI/USD | 57.835 | 0.5742 | -0.23% | 0.21x |
| 9 | TAO/USD | 52.916 | 145.03 | -0.34% | 4.27x |
| 10 | XDG/USD | 52.008 | 0.047107 | -0.12% | 3.61x |
| 11 | PAXG/USD | 51.705 | 3702.43 | +0.02% | 4.06x |
| 12 | BNB/USD | 40.765 | 443.68 | -0.08% | 1.32x |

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

- Persisted scans: 3841; predictions: 36343; observations: 2324726.
- Matured sampled outcomes across 1/6/24/48h: 104544; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 752 (sampled only; not a success-rate estimate).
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

**Writer:** 48893947022 · **Generation:** 3841 · **Legacy run:** 48893947022
**Main quote time:** 2026-12-11T23:05:12.399329+00:00 · **Legacy report time:** 2026-12-11T23:05:45.738248+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39 | 94.51 | -0.03% | 0.72x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | XPL/USD ⭐ | 0.02541 | 93.65 | +1.56% | 2.17x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | XLM/USD | 0.1232 | 90.59 | -0.05% | 1.29x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.10181 | 86.72 | +0.62% | 0.64x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 5 | BCH/USD | 190.3 | 78.74 | -0.18% | 2.20x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | PAXG/USD | 3702.43 | 66.78 | +0.02% | 4.06x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.047107 | 66.39 | -0.12% | 3.61x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 145.03 | 66.20 | -0.34% | 4.27x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 9 | BILL/USD | 0.003889 | 62.51 | -0.49% | 0.94x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 10 | SENT/USD | 0.025731 | 62.23 | -0.34% | 0.18x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 11 | SUI/USD | 0.5742 | 48.77 | -0.23% | 0.21x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 443.68 | 43.57 | -0.08% | 1.32x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02541 | 81.21 | +1.56% | 2.17x | 4440 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

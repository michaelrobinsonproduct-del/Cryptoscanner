# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T22:07:41.431784+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50685537755
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2aeb8b2d977033a8bf177d97456d57e135679cec (atomic ledger/results publication)
**Ledger generation:** 4822 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.409 | 102.656 | 94.724 | +9.92% | -0.63% | 2.11x | 10.6 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04097 | 86.830 | 74.376 | +5.02% | -0.22% | 2.36x | 7.3 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10853 | 85.983 | 78.447 | +3.88% | -1.49% | 24.35x | 7.4 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | STRONG 73/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | APR/USD | 0.02275 | 80.478 | 69.632 | +7.67% | -0.83% | 3.17x | 13.2 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6634 | 79.406 | 73.272 | +10.49% | +0.47% | 1.38x | 9.1 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.91 | 74.572 | 58.674 | +0.63% | +0.18% | 3.02x | 1.5 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.8755 | 74.332 | 73.714 | +7.79% | +0.07% | 1.03x | 10.9 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XMR/USD | 385.01 | 58.319 | 56.974 | +1.23% | -0.65% | 1.46x | 13.2 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1546 | 45.122 | 29.150 | +0.52% | +0.19% | 7.06x | 12.9 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 10 | GEN/USD | 0.02503 | 36.877 | 45.812 | +4.51% | -0.52% | 0.36x | 36.0 | 2026-12-20T22:07:35.704453+00:00 | Not calibrated | WEAK 8/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.724 | 31.409 | -0.63% | 2.11x |
| 2 | ALGO/USD | 78.447 | 0.10853 | -1.49% | 24.35x |
| 3 | NIGHT/USD | 74.376 | 0.04097 | -0.22% | 2.36x |
| 4 | PIEVERSE/USD | 73.714 | 3.8755 | +0.07% | 1.03x |
| 5 | PROS/USD | 73.272 | 0.6634 | +0.47% | 1.38x |
| 6 | APR/USD | 69.632 | 0.02275 | -0.83% | 3.17x |
| 7 | HYPE/USD | 58.674 | 66.91 | +0.18% | 3.02x |
| 8 | XMR/USD | 56.974 | 385.01 | -0.65% | 1.46x |
| 9 | GEN/USD | 45.812 | 0.02503 | -0.52% | 0.36x |
| 10 | PONS/USD | 29.150 | 0.1546 | +0.19% | 7.06x |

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

- Persisted scans: 4822; predictions: 47452; observations: 2913612.
- Matured sampled outcomes across 1/6/24/48h: 140193; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50685537755 · **Generation:** 4822 · **Legacy run:** 50685537755
**Main quote time:** 2026-12-20T22:07:41.431784+00:00 · **Legacy report time:** 2026-12-20T22:08:20.863488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.409 | 102.66 | -0.63% | 2.11x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | NIGHT/USD | 0.04097 | 86.83 | -0.22% | 2.36x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.10853 | 85.98 | -1.49% | 24.35x | STRONG 73/100 | HIGH 65/100 | Do nothing |
| 4 | APR/USD | 0.02275 | 80.48 | -0.83% | 3.17x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 5 | PROS/USD ⭐ | 0.6634 | 79.41 | +0.47% | 1.38x | STRONG 95/100 | HIGH 60/100 | Watch |
| 6 | HYPE/USD ⭐ | 66.91 | 74.57 | +0.18% | 3.02x | STRONG 92/100 | HIGH 55/100 | Watch |
| 7 | PIEVERSE/USD ⭐ | 3.8755 | 74.33 | +0.07% | 1.03x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 8 | XMR/USD | 385.01 | 58.32 | -0.65% | 1.46x | WEAK 44/100 | HIGH 67/100 | Watch |
| 9 | PONS/USD ⭐ | 0.1546 | 45.12 | +0.19% | 7.06x | STRONG 73/100 | HIGH 66/100 | Watch |
| 10 | GEN/USD | 0.02503 | 36.88 | -0.52% | 0.36x | WEAK 8/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6634 | 80.55 | +0.47% | 1.38x | 5927 | STRONG 95/100 | HIGH 60/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8721 | 72.80 | +0.07% | 1.03x | 3269 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.89 | 64.77 | +0.18% | 3.02x | 8143 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1546 | 38.01 | +0.19% | 7.06x | 4637 | MODERATE 69/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PROS/USD, HYPE/USD, PIEVERSE/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

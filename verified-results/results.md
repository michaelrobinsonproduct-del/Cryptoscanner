# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T21:10:16.705146+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47569065960
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3dc63566c897de8029af0ed3972aab01aa575b3e (atomic ledger/results publication)
**Ledger generation:** 3166 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.109734 | 109.467 | 92.968 | +5.78% | +0.30% | 2.92x | 4.9 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 2.995e-06 | 98.988 | 96.661 | +7.70% | +0.17% | 1.15x | 6.7 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 23.274 | 98.115 | 96.131 | +7.66% | +0.22% | 1.09x | 7.7 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04634 | 82.607 | 89.733 | +5.27% | -0.58% | 0.58x | 4.3 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04377 | 82.432 | 76.334 | +9.43% | +0.95% | 1.14x | 6.8 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7491 | 81.818 | 77.787 | +8.69% | +0.90% | 0.95x | 6.7 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ENA/USD | 0.087 | 81.292 | 65.717 | +2.35% | +0.12% | 4.53x | 11.5 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7344 | 73.532 | 55.813 | +0.42% | +0.54% | 4.11x | 4.3 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SUI/USD | 0.5575 | 71.649 | 56.614 | +0.49% | +0.60% | 2.21x | 3.6 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | CC/USD | 0.06711 | 69.681 | 72.921 | +3.97% | +0.68% | 0.34x | 8.9 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | FLR/USD | 0.003747 | 42.228 | 39.096 | +0.35% | +0.54% | 1.04x | 8.0 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | WIF/USD | 0.1161 | 40.049 | 36.121 | +0.87% | +0.35% | 1.22x | 8.6 | 2026-12-05T21:10:07.750734+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 96.661 | 2.995e-06 | +0.17% | 1.15x |
| 2 | VVV/USD | 96.131 | 23.274 | +0.22% | 1.09x |
| 3 | XLM/USD | 92.968 | 0.109734 | +0.30% | 2.92x |
| 4 | HBAR/USD | 89.733 | 0.04634 | -0.58% | 0.58x |
| 5 | TRUMP/USD | 77.787 | 0.7491 | +0.90% | 0.95x |
| 6 | SKY/USD | 76.334 | 0.04377 | +0.95% | 1.14x |
| 7 | CC/USD | 72.921 | 0.06711 | +0.68% | 0.34x |
| 8 | ENA/USD | 65.717 | 0.087 | +0.12% | 4.53x |
| 9 | SUI/USD | 56.614 | 0.5575 | +0.60% | 2.21x |
| 10 | UNI/USD | 55.813 | 3.7344 | +0.54% | 4.11x |
| 11 | FLR/USD | 39.096 | 0.003747 | +0.54% | 1.04x |
| 12 | WIF/USD | 36.121 | 0.1161 | +0.35% | 1.22x |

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

- Persisted scans: 3166; predictions: 28954; observations: 1920108.
- Matured sampled outcomes across 1/6/24/48h: 80553; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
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

**Writer:** 47569065960 · **Generation:** 3166 · **Legacy run:** 47569065960
**Main quote time:** 2026-12-05T21:10:16.705146+00:00 · **Legacy report time:** 2026-12-05T21:10:43.373994+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.109734 | 109.47 | +0.30% | 2.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 2.995e-06 | 98.99 | +0.17% | 1.15x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD ⭐ | 23.274 | 98.11 | +0.22% | 1.09x | STRONG 94/100 | HIGH 62/100 | Watch |
| 4 | HBAR/USD | 0.04634 | 82.61 | -0.58% | 0.58x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04377 | 82.43 | +0.95% | 1.14x | STRONG 86/100 | HIGH 67/100 | Watch |
| 6 | TRUMP/USD | 0.7491 | 81.82 | +0.90% | 0.95x | STRONG 71/100 | HIGH 67/100 | Watch |
| 7 | ENA/USD ⭐ | 0.087 | 81.29 | +0.12% | 4.53x | STRONG 91/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 3.7344 | 73.53 | +0.54% | 4.11x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | SUI/USD | 0.5575 | 71.65 | +0.60% | 2.21x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 10 | CC/USD | 0.06711 | 69.68 | +0.68% | 0.34x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | FLR/USD | 0.003747 | 42.23 | +0.54% | 1.04x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | WIF/USD | 0.1161 | 40.05 | +0.35% | 1.22x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.109889 | 100.00 | +0.30% | 2.92x | 31041 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 2.995e-06 | 94.42 | +0.17% | 1.15x | 16317 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD ⭐ | 23.267 | 86.01 | +0.22% | 1.09x | 20315 | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | MEGA/USD | 0.03709 | 77.60 | +0.71% | 1.07x | 6198 | MODERATE 59/100 | VERY_HIGH 84/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04397 | 76.25 | +0.95% | 1.14x | 5315 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 6 | ENA/USD ⭐ | 0.0871 | 74.99 | +0.12% | 4.53x | 10950 | STRONG 87/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XLM/USD, PEPE/USD, VVV/USD, SKY/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

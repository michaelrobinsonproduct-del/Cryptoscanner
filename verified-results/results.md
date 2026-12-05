# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T20:50:09.182354+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47567174437
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f383d657068446f3919c22da18f4dd6b7e1be28f (atomic ledger/results publication)
**Ledger generation:** 3164 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.04639 | 105.121 | 89.453 | +5.38% | +0.35% | 2.39x | 6.5 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.109505 | 97.653 | 91.784 | +5.56% | +0.80% | 1.19x | 4.2 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEPE/USD | 2.995e-06 | 92.248 | 94.985 | +7.70% | +0.23% | 0.61x | 10.0 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | VVV/USD | 23.25 | 85.143 | 95.914 | +7.54% | -0.49% | 0.17x | 8.2 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MEGA/USD | 0.03693 | 76.030 | 66.470 | +7.70% | +0.71% | 1.60x | 29.9 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7464 | 75.709 | 78.535 | +8.30% | +0.21% | 0.61x | 5.4 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SKY/USD | 0.0434 | 72.820 | 75.120 | +8.50% | +0.00% | 0.77x | 9.2 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 8 | CC/USD | 0.06658 | 66.781 | 67.076 | +3.14% | +0.59% | 0.68x | 9.0 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.087 | 53.265 | 65.730 | +2.35% | -0.80% | 0.15x | 11.5 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 2.958e-06 | 38.711 | 36.619 | +0.27% | +0.07% | 1.18x | 6.8 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BAT/USD | 0.05878 | 35.331 | 35.473 | +0.88% | +0.12% | 0.93x | 6.8 | 2026-12-05T20:50:03.075127+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.914 | 23.25 | -0.49% | 0.17x |
| 2 | PEPE/USD | 94.985 | 2.995e-06 | +0.23% | 0.61x |
| 3 | XLM/USD | 91.784 | 0.109505 | +0.80% | 1.19x |
| 4 | HBAR/USD | 89.453 | 0.04639 | +0.35% | 2.39x |
| 5 | TRUMP/USD | 78.535 | 0.7464 | +0.21% | 0.61x |
| 6 | SKY/USD | 75.120 | 0.0434 | +0.00% | 0.77x |
| 7 | CC/USD | 67.076 | 0.06658 | +0.59% | 0.68x |
| 8 | MEGA/USD | 66.470 | 0.03693 | +0.71% | 1.60x |
| 9 | ENA/USD | 65.730 | 0.087 | -0.80% | 0.15x |
| 10 | SHIB/USD | 36.619 | 2.958e-06 | +0.07% | 1.18x |
| 11 | BAT/USD | 35.473 | 0.05878 | +0.12% | 0.93x |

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

- Persisted scans: 3164; predictions: 28930; observations: 1918894.
- Matured sampled outcomes across 1/6/24/48h: 80490; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47567174437 · **Generation:** 3164 · **Legacy run:** 47567174437
**Main quote time:** 2026-12-05T20:50:09.182354+00:00 · **Legacy report time:** 2026-12-05T20:50:32.912823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04639 | 105.12 | +0.35% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.109505 | 97.65 | +0.80% | 1.19x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD | 2.995e-06 | 92.25 | +0.23% | 0.61x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 4 | VVV/USD | 23.25 | 85.14 | -0.49% | 0.17x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 5 | MEGA/USD | 0.03693 | 76.03 | +0.71% | 1.60x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 6 | TRUMP/USD | 0.7464 | 75.71 | +0.21% | 0.61x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 7 | SKY/USD | 0.0434 | 72.82 | +0.00% | 0.77x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 8 | CC/USD | 0.06658 | 66.78 | +0.59% | 0.68x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.087 | 53.27 | -0.80% | 0.15x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SHIB/USD | 2.958e-06 | 38.71 | +0.07% | 1.18x | WEAK 44/100 | HIGH 62/100 | Watch |
| 11 | BAT/USD | 0.05878 | 35.33 | +0.12% | 0.93x | WEAK 38/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.0464 | 93.69 | +0.35% | 2.39x | 34742 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.109234 | 89.24 | +0.80% | 1.19x | 31182 | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | TON/USD | 0.78 | 80.50 | +0.39% | 1.85x | 7019 | STRONG 75/100 | HIGH 67/100 | Consider small entry |
| 4 | ATOM/USD | 0.9799 | 71.14 | +0.36% | 1.75x | 4965 | STRONG 76/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HBAR/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

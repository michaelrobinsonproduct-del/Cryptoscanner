# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:22:46.966483+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52463394179
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4fcd8c09182747199aaaa3286edac7fc311da308 (atomic ledger/results publication)
**Ledger generation:** 5765 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.547 | 69.175 | 66.716 | +2.26% | -0.05% | 1.27x | 8.3 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5589 | 68.293 | 56.478 | +0.52% | -0.27% | 2.32x | 1.8 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 824.22 | 67.483 | 59.523 | +0.88% | -0.13% | 1.86x | 3.3 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10983 | 64.164 | 61.834 | +3.02% | -0.02% | 1.24x | 8.2 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2349 | 52.975 | 62.318 | +1.30% | -0.12% | 0.13x | 3.6 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | HBAR/USD | 0.04631 | 52.961 | 52.499 | +1.91% | -0.04% | 1.07x | 4.3 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.286292 | 52.195 | 45.915 | +0.70% | +0.05% | 1.60x | 0.4 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.66896 | 51.956 | 50.728 | +1.16% | -0.16% | 1.20x | 4.2 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.768e-06 | 51.643 | 36.643 | +0.37% | +0.00% | 3.18x | 5.3 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | GRASS/USD | 0.3084 | 50.288 | 55.259 | +4.79% | +0.19% | 0.41x | 19.5 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | ZAMA/USD | 0.0295 | 47.933 | 42.833 | +1.94% | -0.20% | 1.61x | 3.4 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | BCH/USD | 185.13 | 40.292 | 42.079 | +0.75% | -0.33% | 0.99x | 4.3 | 2026-12-29T06:22:40.848713+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.716 | 37.547 | -0.05% | 1.27x |
| 2 | NEAR/USD | 62.318 | 2.2349 | -0.12% | 0.13x |
| 3 | ALGO/USD | 61.834 | 0.10983 | -0.02% | 1.24x |
| 4 | ZEC/USD | 59.523 | 824.22 | -0.13% | 1.86x |
| 5 | SUI/USD | 56.478 | 0.5589 | -0.27% | 2.32x |
| 6 | GRASS/USD | 55.259 | 0.3084 | +0.19% | 0.41x |
| 7 | HBAR/USD | 52.499 | 0.04631 | -0.04% | 1.07x |
| 8 | LINK/USD | 50.728 | 7.66896 | -0.16% | 1.20x |
| 9 | TRX/USD | 45.915 | 0.286292 | +0.05% | 1.60x |
| 10 | ZAMA/USD | 42.833 | 0.0295 | -0.20% | 1.61x |
| 11 | BCH/USD | 42.079 | 185.13 | -0.33% | 0.99x |
| 12 | PEPE/USD | 36.643 | 3.768e-06 | +0.00% | 3.18x |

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

- Persisted scans: 5765; predictions: 55289; observations: 3481445.
- Matured sampled outcomes across 1/6/24/48h: 168403; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52463394179 · **Generation:** 5765 · **Legacy run:** 52463394179
**Main quote time:** 2026-12-29T06:22:46.966483+00:00 · **Legacy report time:** 2026-12-29T06:23:15.316695+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.547 | 69.18 | -0.05% | 1.27x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.5589 | 68.29 | -0.27% | 2.32x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 824.22 | 67.48 | -0.13% | 1.86x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.10983 | 64.16 | -0.02% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | NEAR/USD | 2.2349 | 52.98 | -0.12% | 0.13x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | HBAR/USD | 0.04631 | 52.96 | -0.04% | 1.07x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD | 0.286292 | 52.20 | +0.05% | 1.60x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.66896 | 51.96 | -0.16% | 1.20x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | PEPE/USD | 3.768e-06 | 51.64 | +0.00% | 3.18x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | GRASS/USD | 0.3084 | 50.29 | +0.19% | 0.41x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 11 | ZAMA/USD | 0.0295 | 47.93 | -0.20% | 1.61x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 12 | BCH/USD | 185.13 | 40.29 | -0.33% | 0.99x | WEAK 25/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

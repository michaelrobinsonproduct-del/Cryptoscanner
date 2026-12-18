# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T20:27:57.620085+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50380417102
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4aaea2d4b6322be010157078488e7b61886833ab (atomic ledger/results publication)
**Ledger generation:** 4615 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00872 | 94.469 | 83.428 | +9.41% | -0.79% | 3.12x | 23.0 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002735 | 93.850 | 83.190 | +8.53% | -0.87% | 3.39x | 3.7 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 27.597 | 91.897 | 91.559 | +5.79% | -0.07% | 1.07x | 8.0 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3338 | 85.268 | 84.864 | +4.66% | -0.58% | 1.33x | 5.6 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1497.54 | 84.073 | 85.255 | +4.33% | -0.10% | 0.93x | 0.1 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 6 | STX/USD | 0.1951 | 83.040 | 75.609 | +11.87% | -1.51% | 3.62x | 5.1 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 65.42 | 82.597 | 86.058 | +4.66% | +0.06% | 0.62x | 3.1 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.2504 | 78.825 | 80.702 | +6.96% | -0.10% | 0.86x | 6.1 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10645 | 76.530 | 80.407 | +4.30% | -0.78% | 1.00x | 9.4 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5823 | 75.197 | 84.626 | +4.35% | -0.33% | 0.22x | 1.7 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0473781 | 72.256 | 77.524 | +3.84% | -0.21% | 0.58x | 1.9 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 57.4 | 68.939 | 71.245 | +2.45% | -0.16% | 0.85x | 1.7 | 2026-12-18T20:27:49.047092+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.559 | 27.597 | -0.07% | 1.07x |
| 2 | HYPE/USD | 86.058 | 65.42 | +0.06% | 0.62x |
| 3 | ETH/USD | 85.255 | 1497.54 | -0.10% | 0.93x |
| 4 | NEAR/USD | 84.864 | 2.3338 | -0.58% | 1.33x |
| 5 | SUI/USD | 84.626 | 0.5823 | -0.33% | 0.22x |
| 6 | MON/USD | 83.428 | 0.00872 | -0.79% | 3.12x |
| 7 | PUMP/USD | 83.190 | 0.002735 | -0.87% | 3.39x |
| 8 | UNI/USD | 80.702 | 4.2504 | -0.10% | 0.86x |
| 9 | ALGO/USD | 80.407 | 0.10645 | -0.78% | 1.00x |
| 10 | XDG/USD | 77.524 | 0.0473781 | -0.21% | 0.58x |
| 11 | STX/USD | 75.609 | 0.1951 | -1.51% | 3.62x |
| 12 | SOL/USD | 71.245 | 57.4 | -0.16% | 0.85x |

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

- Persisted scans: 4615; predictions: 45244; observations: 2788969.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42218. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50380417102 · **Generation:** 4615 · **Legacy run:** 50380417102
**Main quote time:** 2026-12-18T20:27:57.620085+00:00 · **Legacy report time:** 2026-12-18T20:28:34.736067+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00872 | 94.47 | -0.79% | 3.12x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 2 | PUMP/USD | 0.002735 | 93.85 | -0.87% | 3.39x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 27.597 | 91.90 | -0.07% | 1.07x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD | 2.3338 | 85.27 | -0.58% | 1.33x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1497.54 | 84.07 | -0.10% | 0.93x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 6 | STX/USD | 0.1951 | 83.04 | -1.51% | 3.62x | STRONG 72/100 | VERY_HIGH 70/100 | Do nothing |
| 7 | HYPE/USD | 65.42 | 82.60 | +0.06% | 0.62x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.2504 | 78.83 | -0.10% | 0.86x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ALGO/USD | 0.10645 | 76.53 | -0.78% | 1.00x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.5823 | 75.20 | -0.33% | 0.22x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0473781 | 72.26 | -0.21% | 0.58x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 57.4 | 68.94 | -0.16% | 0.85x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.07621 | 86.69 | +0.11% | 2.10x | 6491 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

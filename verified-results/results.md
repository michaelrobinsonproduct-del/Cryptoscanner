# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T20:27:20.075984+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52165901699
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b0db8c723fcea28151b435da59edd4fcb1e7216 (atomic ledger/results publication)
**Ledger generation:** 5604 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04005 | 84.271 | 72.867 | +4.46% | -0.72% | 3.21x | 5.0 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003353 | 80.869 | 77.735 | +7.16% | -0.21% | 1.42x | 8.9 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 404.48 | 79.135 | 79.805 | +3.95% | +0.26% | 0.80x | 5.7 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 50136.5 | 78.436 | 66.895 | +1.70% | +0.15% | 2.08x | 0.0 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SPX/USD | 0.2764 | 75.747 | 62.908 | +5.34% | -0.43% | 4.09x | 10.9 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | UNI/USD | 4.6459 | 70.505 | 55.311 | +2.24% | +0.04% | 8.13x | 4.7 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEC/USD | 814.34 | 65.957 | 60.821 | +1.33% | -0.75% | 1.89x | 7.0 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 60.9 | 65.930 | 65.627 | +1.64% | -0.07% | 1.06x | 1.6 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1605.69 | 64.711 | 66.855 | +1.75% | +0.09% | 0.74x | 0.7 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.71858 | 57.176 | 56.497 | +4.28% | -0.03% | 1.08x | 33.5 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | BNB/USD | 470.55 | 52.616 | 37.340 | +0.84% | +0.06% | 5.05x | 1.9 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5734 | 51.297 | 43.025 | +0.56% | +0.10% | 1.77x | 1.7 | 2026-12-27T20:27:13.308353+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 79.805 | 404.48 | +0.26% | 0.80x |
| 2 | PUMP/USD | 77.735 | 0.003353 | -0.21% | 1.42x |
| 3 | NIGHT/USD | 72.867 | 0.04005 | -0.72% | 3.21x |
| 4 | XBT/USD | 66.895 | 50136.5 | +0.15% | 2.08x |
| 5 | ETH/USD | 66.855 | 1605.69 | +0.09% | 0.74x |
| 6 | SOL/USD | 65.627 | 60.9 | -0.07% | 1.06x |
| 7 | SPX/USD | 62.908 | 0.2764 | -0.43% | 4.09x |
| 8 | ZEC/USD | 60.821 | 814.34 | -0.75% | 1.89x |
| 9 | DGAI/USD | 56.497 | 0.71858 | -0.03% | 1.08x |
| 10 | UNI/USD | 55.311 | 4.6459 | +0.04% | 8.13x |
| 11 | SUI/USD | 43.025 | 0.5734 | +0.10% | 1.77x |
| 12 | BNB/USD | 37.340 | 470.55 | +0.06% | 5.05x |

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

- Persisted scans: 5604; predictions: 54120; observations: 3384111.
- Matured sampled outcomes across 1/6/24/48h: 164196; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52165901699 · **Generation:** 5604 · **Legacy run:** 52165901699
**Main quote time:** 2026-12-27T20:27:20.075984+00:00 · **Legacy report time:** 2026-12-27T20:27:52.600492+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04005 | 84.27 | -0.72% | 3.21x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.003353 | 80.87 | -0.21% | 1.42x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 404.48 | 79.14 | +0.26% | 0.80x | STRONG 70/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 50136.5 | 78.44 | +0.15% | 2.08x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | SPX/USD | 0.2764 | 75.75 | -0.43% | 4.09x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 6 | UNI/USD | 4.6459 | 70.51 | +0.04% | 8.13x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | ZEC/USD | 814.34 | 65.96 | -0.75% | 1.89x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 60.9 | 65.93 | -0.07% | 1.06x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1605.69 | 64.71 | +0.09% | 0.74x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | DGAI/USD | 0.71858 | 57.18 | -0.03% | 1.08x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | BNB/USD | 470.55 | 52.62 | +0.06% | 5.05x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | SUI/USD | 0.5734 | 51.30 | +0.10% | 1.77x | MODERATE 61/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 50152.2 | 77.51 | +0.15% | 2.08x | 116165 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

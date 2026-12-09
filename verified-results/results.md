# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:13:41.914567+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48267855573
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b2b2d7a85dd0870b63517f25058a88347a6753e (atomic ledger/results publication)
**Ledger generation:** 3525 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.7991 | 78.845 | 64.339 | +1.34% | -0.10% | 7.35x | 0.1 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | APE/USD | 0.0432 | 75.054 | 67.135 | +7.28% | +1.17% | 1.20x | 20.9 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.65 | 73.929 | 69.043 | +2.24% | +0.10% | 1.44x | 3.3 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48387.5 | 70.126 | 71.178 | +2.31% | -0.23% | 1.01x | 0.0 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.3318 | 67.191 | 75.000 | +10.09% | -0.89% | 0.66x | 9.1 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SOL/USD | 60.39 | 66.059 | 62.500 | +1.19% | +0.00% | 1.36x | 1.7 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.08848 | 61.926 | 68.996 | +11.69% | +0.27% | 0.16x | 24.9 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0486977 | 56.153 | 49.058 | +0.36% | -0.22% | 1.82x | 3.7 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1440.47 | 54.132 | 60.578 | +0.85% | -0.14% | 0.42x | 0.7 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.121789 | 48.489 | 46.470 | +0.43% | -0.00% | 1.20x | 2.5 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LTC/USD | 35.08 | 47.122 | 54.699 | +0.40% | -0.09% | 0.28x | 5.7 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.06916 | 44.355 | 45.693 | +1.93% | +0.38% | 0.68x | 4.3 | 2026-12-09T09:13:34.234021+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 75.000 | 0.3318 | -0.89% | 0.66x |
| 2 | XBT/USD | 71.178 | 48387.5 | -0.23% | 1.01x |
| 3 | HYPE/USD | 69.043 | 60.65 | +0.10% | 1.44x |
| 4 | USELESS/USD | 68.996 | 0.08848 | +0.27% | 0.16x |
| 5 | APE/USD | 67.135 | 0.0432 | +1.17% | 1.20x |
| 6 | XRP/USD | 64.339 | 0.7991 | -0.10% | 7.35x |
| 7 | SOL/USD | 62.500 | 60.39 | +0.00% | 1.36x |
| 8 | ETH/USD | 60.578 | 1440.47 | -0.14% | 0.42x |
| 9 | LTC/USD | 54.699 | 35.08 | -0.09% | 0.28x |
| 10 | XDG/USD | 49.058 | 0.0486977 | -0.22% | 1.82x |
| 11 | XLM/USD | 46.470 | 0.121789 | -0.00% | 1.20x |
| 12 | CC/USD | 45.693 | 0.06916 | +0.38% | 0.68x |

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

- Persisted scans: 3525; predictions: 33028; observations: 2136581.
- Matured sampled outcomes across 1/6/24/48h: 93182; gap abstentions: 35761. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48267855573 · **Generation:** 3525 · **Legacy run:** 48267855573
**Main quote time:** 2026-12-09T09:13:41.914567+00:00 · **Legacy report time:** 2026-12-09T09:14:08.513739+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.7991 | 78.84 | -0.10% | 7.35x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | APE/USD ⭐ | 0.0432 | 75.05 | +1.17% | 1.20x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | HYPE/USD ⭐ | 60.65 | 73.93 | +0.10% | 1.44x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 48387.5 | 70.13 | -0.23% | 1.01x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 5 | ANTS/USD | 0.3318 | 67.19 | -0.89% | 0.66x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 6 | SOL/USD | 60.39 | 66.06 | +0.00% | 1.36x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 7 | USELESS/USD | 0.08848 | 61.93 | +0.27% | 0.16x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | XDG/USD | 0.0486977 | 56.15 | -0.22% | 1.82x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1440.47 | 54.13 | -0.14% | 0.42x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.121789 | 48.49 | -0.00% | 1.20x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | LTC/USD | 35.08 | 47.12 | -0.09% | 0.28x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | CC/USD | 0.06916 | 44.35 | +0.38% | 0.68x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.58 | 76.24 | +0.10% | 1.44x | 12871 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | APE/USD ⭐ | 0.0432 | 75.88 | +1.17% | 1.20x | 6636 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | PONS/USD | 0.1237 | 75.38 | +0.65% | 2.20x | 2381 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** APE/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

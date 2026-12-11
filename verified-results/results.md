# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T19:45:26.233705+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48860526148
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed5a6459947c93c7e774034f3526a5883f45b463 (atomic ledger/results publication)
**Ledger generation:** 3825 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10243 | 113.097 | 92.670 | +6.08% | +1.09% | 3.31x | 9.8 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 39.65 | 95.364 | 98.740 | +10.05% | -0.43% | 0.88x | 2.5 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5769 | 75.187 | 62.358 | +1.18% | +0.03% | 2.27x | 1.7 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.12178 | 75.185 | 75.639 | +3.83% | +0.08% | 0.91x | 3.5 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.0338 | 67.709 | 63.460 | +7.85% | +2.11% | 0.37x | 32.7 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.025221 | 65.148 | 73.275 | +8.66% | -0.48% | 0.43x | 5.6 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ADA/USD | 0.124974 | 63.845 | 48.096 | +0.56% | +0.15% | 5.65x | 6.2 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PAXG/USD | 3692.37 | 63.785 | 49.328 | +1.20% | -0.11% | 304.65x | 0.8 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5439 | 62.457 | 46.905 | +2.03% | +0.11% | 3.95x | 3.7 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 10 | TAO/USD | 145.421 | 62.148 | 53.884 | +0.52% | +0.04% | 1.80x | 4.8 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0471522 | 53.124 | 54.092 | +0.55% | +0.29% | 0.76x | 0.6 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04674 | 48.660 | 33.446 | +0.28% | +0.04% | 5.31x | 4.3 | 2026-12-11T19:45:20.140032+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.740 | 39.65 | -0.43% | 0.88x |
| 2 | ALGO/USD | 92.670 | 0.10243 | +1.09% | 3.31x |
| 3 | XLM/USD | 75.639 | 0.12178 | +0.08% | 0.91x |
| 4 | SENT/USD | 73.275 | 0.025221 | -0.48% | 0.43x |
| 5 | FIGHT/USD | 63.460 | 0.0338 | +2.11% | 0.37x |
| 6 | SUI/USD | 62.358 | 0.5769 | +0.03% | 2.27x |
| 7 | XDG/USD | 54.092 | 0.0471522 | +0.29% | 0.76x |
| 8 | TAO/USD | 53.884 | 145.421 | +0.04% | 1.80x |
| 9 | PAXG/USD | 49.328 | 3692.37 | -0.11% | 304.65x |
| 10 | ADA/USD | 48.096 | 0.124974 | +0.15% | 5.65x |
| 11 | DOT/USD | 46.905 | 0.5439 | +0.11% | 3.95x |
| 12 | HBAR/USD | 33.446 | 0.04674 | +0.04% | 5.31x |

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

- Persisted scans: 3825; predictions: 36151; observations: 2315129.
- Matured sampled outcomes across 1/6/24/48h: 103818; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 730 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48860526148 · **Generation:** 3825 · **Legacy run:** 48860526148
**Main quote time:** 2026-12-11T19:45:26.233705+00:00 · **Legacy report time:** 2026-12-11T19:46:04.283770+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10243 | 113.10 | +1.09% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 39.65 | 95.36 | -0.43% | 0.88x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | SUI/USD | 0.5769 | 75.19 | +0.03% | 2.27x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.12178 | 75.18 | +0.08% | 0.91x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | FIGHT/USD | 0.0338 | 67.71 | +2.11% | 0.37x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 6 | SENT/USD | 0.025221 | 65.15 | -0.48% | 0.43x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 7 | ADA/USD | 0.124974 | 63.84 | +0.15% | 5.65x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | PAXG/USD | 3692.37 | 63.78 | -0.11% | 304.65x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | DOT/USD | 0.5439 | 62.46 | +0.11% | 3.95x | STRONG 76/100 | HIGH 60/100 | Watch |
| 10 | TAO/USD | 145.421 | 62.15 | +0.04% | 1.80x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0471522 | 53.12 | +0.29% | 0.76x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | HBAR/USD | 0.04674 | 48.66 | +0.04% | 5.31x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10262 | 96.26 | +1.09% | 3.31x | 17932 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD | 1.5299 | 74.36 | +0.28% | 1.08x | 7452 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

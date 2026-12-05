# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T06:40:42.662378+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47489637829
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f1d03fda21953f860421c402d19fe12b5d042cf1 (atomic ledger/results publication)
**Ledger generation:** 3094 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.645 | 84.204 | 82.930 | +4.75% | -0.04% | 1.15x | 10.6 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04703 | 82.454 | 69.150 | +2.82% | -0.34% | 3.21x | 4.3 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SKY/USD | 0.0422 | 77.993 | 66.989 | +5.50% | -0.80% | 6.04x | 11.9 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002275 | 77.861 | 69.361 | +3.32% | -1.30% | 25.15x | 13.2 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.06795 | 69.042 | 75.225 | +5.27% | -0.64% | 0.70x | 7.4 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.0883 | 65.860 | 76.520 | +3.88% | -1.45% | 0.66x | 11.3 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7285 | 65.087 | 71.132 | +5.70% | -1.43% | 1.11x | 16.5 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.10594 | 62.403 | 67.991 | +2.12% | -0.52% | 0.70x | 3.7 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04481 | 61.078 | 65.330 | +1.79% | -0.47% | 0.81x | 4.5 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74282 | 60.445 | 61.255 | +1.02% | -0.62% | 1.23x | 1.8 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5601 | 59.892 | 59.902 | +0.96% | -0.94% | 1.47x | 3.6 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TON/USD | 0.723 | 58.445 | 69.927 | +5.24% | -1.09% | 0.40x | 13.9 | 2026-12-05T06:40:34.532878+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.930 | 22.645 | -0.04% | 1.15x |
| 2 | ENA/USD | 76.520 | 0.0883 | -1.45% | 0.66x |
| 3 | CC/USD | 75.225 | 0.06795 | -0.64% | 0.70x |
| 4 | TRUMP/USD | 71.132 | 0.7285 | -1.43% | 1.11x |
| 5 | TON/USD | 69.927 | 0.723 | -1.09% | 0.40x |
| 6 | PUMP/USD | 69.361 | 0.002275 | -1.30% | 25.15x |
| 7 | NIGHT/USD | 69.150 | 0.04703 | -0.34% | 3.21x |
| 8 | XLM/USD | 67.991 | 0.10594 | -0.52% | 0.70x |
| 9 | SKY/USD | 66.989 | 0.0422 | -0.80% | 6.04x |
| 10 | HBAR/USD | 65.330 | 0.04481 | -0.47% | 0.81x |
| 11 | XRP/USD | 61.255 | 0.74282 | -0.62% | 1.23x |
| 12 | SUI/USD | 59.902 | 0.5601 | -0.94% | 1.47x |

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

- Persisted scans: 3094; predictions: 28127; observations: 1876406.
- Matured sampled outcomes across 1/6/24/48h: 77662; gap abstentions: 31061. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47489637829 · **Generation:** 3094 · **Legacy run:** 47489637829
**Main quote time:** 2026-12-05T06:40:42.662378+00:00 · **Legacy report time:** 2026-12-05T06:41:07.853022+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.645 | 84.20 | -0.04% | 1.15x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 2 | NIGHT/USD | 0.04703 | 82.45 | -0.34% | 3.21x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD | 0.0422 | 77.99 | -0.80% | 6.04x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 4 | PUMP/USD | 0.002275 | 77.86 | -1.30% | 25.15x | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | CC/USD | 0.06795 | 69.04 | -0.64% | 0.70x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD | 0.0883 | 65.86 | -1.45% | 0.66x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 7 | TRUMP/USD | 0.7285 | 65.09 | -1.43% | 1.11x | WEAK 38/100 | VERY_HIGH 78/100 | Do nothing |
| 8 | XLM/USD | 0.10594 | 62.40 | -0.52% | 0.70x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | HBAR/USD | 0.04481 | 61.08 | -0.47% | 0.81x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.74282 | 60.45 | -0.62% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | SUI/USD | 0.5601 | 59.89 | -0.94% | 1.47x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | TON/USD | 0.723 | 58.45 | -1.09% | 0.40x | WEAK 29/100 | EXTREME 86/100 | Do nothing |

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

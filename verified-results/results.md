# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T03:40:59.083842+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50218183690
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4fa5f2d51f629256d3568d19042dbffc9fee0548 (atomic ledger/results publication)
**Ledger generation:** 4552 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03583 | 71.703 | 60.935 | +2.37% | +0.53% | 1.81x | 5.6 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.128195 | 63.118 | 58.781 | +0.97% | +0.15% | 1.36x | 6.1 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1171 | 62.500 | 60.431 | +1.39% | -0.09% | 1.25x | 8.5 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.251 | 61.763 | 59.879 | +0.95% | +0.01% | 1.18x | 3.6 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | QNT/USD | 116.45 | 59.398 | 44.527 | +0.93% | -0.03% | 2.62x | 6.9 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.765 | 56.202 | 58.318 | +0.48% | -0.03% | 0.81x | 0.1 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.5634 | 54.741 | 60.888 | +0.97% | +0.07% | 0.35x | 1.8 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | VVV/USD | 26.757 | 54.665 | 59.547 | +2.57% | +0.83% | 0.10x | 9.7 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.52979 | 53.555 | 60.849 | +1.08% | -0.07% | 0.31x | 3.4 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | WLD/USD | 0.2289 | 53.181 | 60.945 | +3.43% | -0.31% | 0.38x | 13.1 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5804 | 42.995 | 51.622 | +1.90% | -0.10% | 0.19x | 3.4 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ICP/USD | 1.461 | 42.114 | 42.830 | +1.32% | +0.00% | 0.93x | 6.8 | 2026-12-18T03:40:50.609896+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 60.945 | 0.2289 | -0.31% | 0.38x |
| 2 | NIGHT/USD | 60.935 | 0.03583 | +0.53% | 1.81x |
| 3 | SUI/USD | 60.888 | 0.5634 | +0.07% | 0.35x |
| 4 | LINK/USD | 60.849 | 7.52979 | -0.07% | 0.31x |
| 5 | ENA/USD | 60.431 | 0.1171 | -0.09% | 1.25x |
| 6 | NEAR/USD | 59.879 | 2.251 | +0.01% | 1.18x |
| 7 | VVV/USD | 59.547 | 26.757 | +0.83% | 0.10x |
| 8 | ADA/USD | 58.781 | 0.128195 | +0.15% | 1.36x |
| 9 | XRP/USD | 58.318 | 0.765 | -0.03% | 0.81x |
| 10 | DOT/USD | 51.622 | 0.5804 | -0.10% | 0.19x |
| 11 | QNT/USD | 44.527 | 116.45 | -0.03% | 2.62x |
| 12 | ICP/USD | 42.830 | 1.461 | +0.00% | 0.93x |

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

- Persisted scans: 4552; predictions: 44495; observations: 2751147.
- Matured sampled outcomes across 1/6/24/48h: 132635; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50218183690 · **Generation:** 4552 · **Legacy run:** 50218183690
**Main quote time:** 2026-12-18T03:40:59.083842+00:00 · **Legacy report time:** 2026-12-18T03:41:27.798824+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03583 | 71.70 | +0.53% | 1.81x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.128195 | 63.12 | +0.15% | 1.36x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.1171 | 62.50 | -0.09% | 1.25x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD | 2.251 | 61.76 | +0.01% | 1.18x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 5 | QNT/USD | 116.45 | 59.40 | -0.03% | 2.62x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.765 | 56.20 | -0.03% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | SUI/USD | 0.5634 | 54.74 | +0.07% | 0.35x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | VVV/USD | 26.757 | 54.66 | +0.83% | 0.10x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.52979 | 53.55 | -0.07% | 0.31x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | WLD/USD | 0.2289 | 53.18 | -0.31% | 0.38x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | DOT/USD | 0.5804 | 43.00 | -0.10% | 0.19x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ICP/USD | 1.461 | 42.11 | +0.00% | 0.93x | WEAK 41/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03588 | 76.73 | +0.53% | 1.81x | 17092 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.128195 | 57.79 | +0.15% | 1.36x | 11270 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

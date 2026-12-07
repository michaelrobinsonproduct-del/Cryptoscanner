# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:06:29.878640+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47795568895
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9f116ac89707bfeb15914595847008590c44a2e4 (atomic ledger/results publication)
**Ledger generation:** 3374 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.695e-06 | 101.560 | 89.397 | +5.30% | -0.57% | 2.73x | 5.4 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.80683 | 100.591 | 88.873 | +4.89% | -0.66% | 4.01x | 0.7 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 24.765 | 96.755 | 83.995 | +5.54% | -0.45% | 3.21x | 8.5 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 320.03 | 88.632 | 90.452 | +7.31% | -0.18% | 0.91x | 19.1 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ETH/USD | 1500.63 | 87.977 | 89.181 | +4.89% | -0.52% | 1.14x | 0.1 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRX/USD | 0.266312 | 74.853 | 59.873 | +0.95% | -0.00% | 4.32x | 1.8 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122547 | 73.882 | 68.304 | +2.41% | +0.29% | 1.41x | 5.2 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 48002 | 73.291 | 79.379 | +3.48% | -0.41% | 0.60x | 0.0 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5992 | 66.973 | 68.366 | +2.15% | -0.17% | 0.94x | 3.3 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 62.56 | 64.096 | 69.542 | +2.31% | -0.32% | 0.61x | 3.2 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ZEC/USD | 829.17 | 64.013 | 62.959 | +1.42% | -0.07% | 1.14x | 4.0 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0502144 | 62.457 | 71.886 | +2.48% | -0.34% | 0.23x | 1.0 | 2026-12-07T10:06:21.220118+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.452 | 320.03 | -0.18% | 0.91x |
| 2 | PEPE/USD | 89.397 | 3.695e-06 | -0.57% | 2.73x |
| 3 | ETH/USD | 89.181 | 1500.63 | -0.52% | 1.14x |
| 4 | XRP/USD | 88.873 | 0.80683 | -0.66% | 4.01x |
| 5 | VVV/USD | 83.995 | 24.765 | -0.45% | 3.21x |
| 6 | XBT/USD | 79.379 | 48002 | -0.41% | 0.60x |
| 7 | XDG/USD | 71.886 | 0.0502144 | -0.34% | 0.23x |
| 8 | SOL/USD | 69.542 | 62.56 | -0.32% | 0.61x |
| 9 | SUI/USD | 68.366 | 0.5992 | -0.17% | 0.94x |
| 10 | XLM/USD | 68.304 | 0.122547 | +0.29% | 1.41x |
| 11 | ZEC/USD | 62.959 | 829.17 | -0.07% | 1.14x |
| 12 | TRX/USD | 59.873 | 0.266312 | -0.00% | 4.32x |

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

- Persisted scans: 3374; predictions: 31412; observations: 2046456.
- Matured sampled outcomes across 1/6/24/48h: 89081; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47795568895 · **Generation:** 3374 · **Legacy run:** 47795568895
**Main quote time:** 2026-12-07T10:06:29.878640+00:00 · **Legacy report time:** 2026-12-07T10:07:04.473884+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.695e-06 | 101.56 | -0.57% | 2.73x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.80683 | 100.59 | -0.66% | 4.01x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 24.765 | 96.76 | -0.45% | 3.21x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 320.03 | 88.63 | -0.18% | 0.91x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD | 1500.63 | 87.98 | -0.52% | 1.14x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 6 | TRX/USD | 0.266312 | 74.85 | -0.00% | 4.32x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | XLM/USD ⭐ | 0.122547 | 73.88 | +0.29% | 1.41x | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 48002 | 73.29 | -0.41% | 0.60x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5992 | 66.97 | -0.17% | 0.94x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 62.56 | 64.10 | -0.32% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | ZEC/USD | 829.17 | 64.01 | -0.07% | 1.14x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0502144 | 62.46 | -0.34% | 0.23x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12255 | 73.44 | +0.29% | 1.41x | 10521 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

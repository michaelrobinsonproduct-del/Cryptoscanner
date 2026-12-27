# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T08:58:36.545027+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52083249169
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a75c815fcb2368869d1bb9aeb60c23c9cc484b67 (atomic ledger/results publication)
**Ledger generation:** 5557 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1598.14 | 79.854 | 63.849 | +1.27% | +0.20% | 5.52x | 0.1 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.80736 | 72.978 | 57.749 | +0.41% | +0.05% | 3.31x | 0.2 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 815.43 | 69.464 | 64.350 | +1.47% | +0.46% | 1.28x | 1.8 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 49760.2 | 68.489 | 61.551 | +0.94% | +0.10% | 1.64x | 0.0 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 4.7146 | 63.283 | 62.047 | +3.75% | -0.27% | 1.26x | 8.9 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.0639 | 60.575 | 66.243 | +4.74% | -0.25% | 0.56x | 11.0 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | LINK/USD | 7.89081 | 58.349 | 42.016 | +0.95% | +0.27% | 7.22x | 3.2 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 4.677 | 53.655 | 58.895 | +6.68% | -0.60% | 0.78x | 37.8 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 17/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | SOL/USD | 60.44 | 51.280 | 60.247 | +0.87% | -0.03% | 0.12x | 1.7 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.116224 | 45.142 | 44.550 | +0.63% | -0.00% | 1.06x | 1.2 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.03879 | 44.852 | 46.680 | +1.17% | -0.61% | 1.12x | 2.6 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ALGO/USD | 0.10765 | 43.372 | 49.145 | +1.40% | +0.08% | 0.38x | 2.8 | 2026-12-27T08:58:30.120469+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 66.243 | 0.0639 | -0.25% | 0.56x |
| 2 | ZEC/USD | 64.350 | 815.43 | +0.46% | 1.28x |
| 3 | ETH/USD | 63.849 | 1598.14 | +0.20% | 5.52x |
| 4 | UNI/USD | 62.047 | 4.7146 | -0.27% | 1.26x |
| 5 | XBT/USD | 61.551 | 49760.2 | +0.10% | 1.64x |
| 6 | SOL/USD | 60.247 | 60.44 | -0.03% | 0.12x |
| 7 | PIEVERSE/USD | 58.895 | 4.677 | -0.60% | 0.78x |
| 8 | XRP/USD | 57.749 | 0.80736 | +0.05% | 3.31x |
| 9 | ALGO/USD | 49.145 | 0.10765 | +0.08% | 0.38x |
| 10 | NIGHT/USD | 46.680 | 0.03879 | -0.61% | 1.12x |
| 11 | XLM/USD | 44.550 | 0.116224 | -0.00% | 1.06x |
| 12 | LINK/USD | 42.016 | 7.89081 | +0.27% | 7.22x |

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

- Persisted scans: 5557; predictions: 53560; observations: 3355723.
- Matured sampled outcomes across 1/6/24/48h: 162356; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52083249169 · **Generation:** 5557 · **Legacy run:** 52083249169
**Main quote time:** 2026-12-27T08:58:36.545027+00:00 · **Legacy report time:** 2026-12-27T08:59:08.090931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1598.14 | 79.85 | +0.20% | 5.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD | 0.80736 | 72.98 | +0.05% | 3.31x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 815.43 | 69.46 | +0.46% | 1.28x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 49760.2 | 68.49 | +0.10% | 1.64x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.7146 | 63.28 | -0.27% | 1.26x | WEAK 42/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.0639 | 60.57 | -0.25% | 0.56x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | LINK/USD | 7.89081 | 58.35 | +0.27% | 7.22x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | PIEVERSE/USD | 4.677 | 53.66 | -0.60% | 0.78x | WEAK 17/100 | EXTREME 85/100 | Do nothing |
| 9 | SOL/USD | 60.44 | 51.28 | -0.03% | 0.12x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.116224 | 45.14 | -0.00% | 1.06x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | NIGHT/USD | 0.03879 | 44.85 | -0.61% | 1.12x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 12 | ALGO/USD | 0.10765 | 43.37 | +0.08% | 0.38x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1598.11 | 75.68 | +0.20% | 5.52x | 28598 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 815.63 | 68.97 | +0.46% | 1.28x | 14619 | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 49750.9 | 65.86 | +0.10% | 1.64x | 110218 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, ZEC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

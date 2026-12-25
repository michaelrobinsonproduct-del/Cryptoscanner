# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T07:41:24.152359+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51748335362
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c39b23882bd29fd209f686938dda24753de8e727 (atomic ledger/results publication)
**Ledger generation:** 5356 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03881 | 103.731 | 92.439 | +6.89% | -0.74% | 6.10x | 2.6 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 49518.4 | 65.513 | 59.764 | +0.68% | -0.25% | 1.70x | 0.0 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81504 | 64.960 | 58.666 | +0.57% | -0.28% | 1.77x | 0.6 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08368 | 60.735 | 45.436 | +1.43% | +0.06% | 3.11x | 1.2 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5636 | 56.006 | 39.760 | +0.82% | +0.25% | 6.55x | 1.8 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SOL/USD | 61.46 | 55.726 | 57.275 | +0.44% | -0.13% | 0.91x | 1.6 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XMR/USD | 389.17 | 55.615 | 61.174 | +1.30% | +0.37% | 0.26x | 5.9 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2582 | 54.260 | 56.551 | +0.60% | +0.05% | 0.74x | 5.3 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1568.15 | 53.483 | 57.994 | +0.50% | -0.25% | 0.67x | 1.0 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.120603 | 52.018 | 54.427 | +0.62% | -0.22% | 0.87x | 0.6 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.131525 | 42.788 | 51.306 | +0.40% | -0.15% | 0.22x | 2.7 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | WLFI/USD | 0.00696 | 27.036 | 21.101 | +0.43% | -0.29% | 1.74x | 28.8 | 2026-12-25T07:41:17.132903+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.439 | 0.03881 | -0.74% | 6.10x |
| 2 | XMR/USD | 61.174 | 389.17 | +0.37% | 0.26x |
| 3 | XBT/USD | 59.764 | 49518.4 | -0.25% | 1.70x |
| 4 | XRP/USD | 58.666 | 0.81504 | -0.28% | 1.77x |
| 5 | ETH/USD | 57.994 | 1568.15 | -0.25% | 0.67x |
| 6 | SOL/USD | 57.275 | 61.46 | -0.13% | 0.91x |
| 7 | NEAR/USD | 56.551 | 2.2582 | +0.05% | 0.74x |
| 8 | XLM/USD | 54.427 | 0.120603 | -0.22% | 0.87x |
| 9 | ADA/USD | 51.306 | 0.131525 | -0.15% | 0.22x |
| 10 | CC/USD | 45.436 | 0.08368 | +0.06% | 3.11x |
| 11 | DOT/USD | 39.760 | 0.5636 | +0.25% | 6.55x |
| 12 | WLFI/USD | 21.101 | 0.00696 | -0.29% | 1.74x |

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

- Persisted scans: 5356; predictions: 51970; observations: 3234478.
- Matured sampled outcomes across 1/6/24/48h: 154574; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51748335362 · **Generation:** 5356 · **Legacy run:** 51748335362
**Main quote time:** 2026-12-25T07:41:24.152359+00:00 · **Legacy report time:** 2026-12-25T07:41:51.972781+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03881 | 103.73 | -0.74% | 6.10x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 49518.4 | 65.51 | -0.25% | 1.70x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.81504 | 64.96 | -0.28% | 1.77x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.08368 | 60.74 | +0.06% | 3.11x | STRONG 85/100 | HIGH 60/100 | Watch |
| 5 | DOT/USD | 0.5636 | 56.01 | +0.25% | 6.55x | STRONG 83/100 | HIGH 60/100 | Watch |
| 6 | SOL/USD | 61.46 | 55.73 | -0.13% | 0.91x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | XMR/USD | 389.17 | 55.62 | +0.37% | 0.26x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.2582 | 54.26 | +0.05% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1568.15 | 53.48 | -0.25% | 0.67x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.120603 | 52.02 | -0.22% | 0.87x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | ADA/USD | 0.131525 | 42.79 | -0.15% | 0.22x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | WLFI/USD | 0.00696 | 27.04 | -0.29% | 1.74x | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.68065 | 73.52 | +0.80% | 1.14x | 43387 | MODERATE 67/100 | HIGH 68/100 | Watch |
| 2 | ESPORTS/USD | 0.00865 | 67.03 | +5.95% | 1.31x | 1111 | MODERATE 69/100 | EXTREME 89/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.08368 | 63.57 | +0.06% | 3.11x | 6954 | STRONG 87/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

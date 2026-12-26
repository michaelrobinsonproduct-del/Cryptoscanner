# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T02:01:44.637879+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51880371972
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b67414b95dbf53cac065301fc352a54989c818a9 (atomic ledger/results publication)
**Ledger generation:** 5430 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49989.8 | 71.773 | 56.745 | +0.25% | +0.01% | 2.66x | 0.0 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 414.18 | 57.130 | 54.822 | +0.87% | +0.30% | 1.08x | 12.6 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106664 | 56.743 | 48.202 | +1.80% | -1.29% | 7.76x | 5.4 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | TAO/USD | 176.4107 | 54.844 | 53.875 | +1.54% | -1.19% | 1.69x | 10.5 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1313 | 54.801 | 40.181 | +1.08% | -0.08% | 3.64x | 15.2 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEC/USD | 817.43 | 51.465 | 57.901 | +0.81% | +0.18% | 0.27x | 5.5 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CC/USD | 0.08996 | 45.569 | 50.075 | +1.41% | +0.00% | 0.55x | 1.1 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2709 | 38.753 | 47.338 | +0.62% | -0.27% | 0.28x | 4.8 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | VVV/USD | 32.727 | 37.583 | 40.748 | +0.87% | +0.23% | 0.57x | 7.0 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.962e-06 | 32.606 | 42.205 | +1.15% | -0.05% | 0.07x | 5.0 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.04748 | 24.418 | 32.323 | +0.30% | -0.15% | 0.28x | 6.3 | 2026-12-26T02:01:35.464809+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 57.901 | 817.43 | +0.18% | 0.27x |
| 2 | XBT/USD | 56.745 | 49989.8 | +0.01% | 2.66x |
| 3 | XMR/USD | 54.822 | 414.18 | +0.30% | 1.08x |
| 4 | TAO/USD | 53.875 | 176.4107 | -1.19% | 1.69x |
| 5 | CC/USD | 50.075 | 0.08996 | +0.00% | 0.55x |
| 6 | CAP/USD | 48.202 | 0.106664 | -1.29% | 7.76x |
| 7 | NEAR/USD | 47.338 | 2.2709 | -0.27% | 0.28x |
| 8 | PEPE/USD | 42.205 | 3.962e-06 | -0.05% | 0.07x |
| 9 | VVV/USD | 40.748 | 32.727 | +0.23% | 0.57x |
| 10 | ENA/USD | 40.181 | 0.1313 | -0.08% | 3.64x |
| 11 | HBAR/USD | 32.323 | 0.04748 | -0.15% | 0.28x |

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

- Persisted scans: 5430; predictions: 52810; observations: 3279100.
- Matured sampled outcomes across 1/6/24/48h: 157911; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51880371972 · **Generation:** 5430 · **Legacy run:** 51880371972
**Main quote time:** 2026-12-26T02:01:44.637879+00:00 · **Legacy report time:** 2026-12-26T02:02:08.489338+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49989.8 | 71.77 | +0.01% | 2.66x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 414.18 | 57.13 | +0.30% | 1.08x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 3 | CAP/USD | 0.106664 | 56.74 | -1.29% | 7.76x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 4 | TAO/USD | 176.4107 | 54.84 | -1.19% | 1.69x | WEAK 42/100 | VERY_HIGH 71/100 | Watch |
| 5 | ENA/USD | 0.1313 | 54.80 | -0.08% | 3.64x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | ZEC/USD | 817.43 | 51.46 | +0.18% | 0.27x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | CC/USD | 0.08996 | 45.57 | +0.00% | 0.55x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.2709 | 38.75 | -0.27% | 0.28x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | VVV/USD | 32.727 | 37.58 | +0.23% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.962e-06 | 32.61 | -0.05% | 0.07x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HBAR/USD | 0.04748 | 24.42 | -0.15% | 0.28x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 414.5 | 56.41 | +0.30% | 1.08x | 13178 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

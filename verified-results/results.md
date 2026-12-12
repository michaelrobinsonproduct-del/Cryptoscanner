# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T02:50:24.622543+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48921003679
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 863f85db8c95b231906fb573502d0c8bd1eaaa08 (atomic ledger/results publication)
**Ledger generation:** 3858 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 723.85 | 61.882 | 60.090 | +0.96% | +0.19% | 1.08x | 3.3 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1313 | 60.992 | 68.696 | +9.87% | -0.30% | 0.38x | 15.2 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | SUI/USD | 0.5793 | 57.701 | 56.684 | +0.36% | +0.19% | 1.01x | 1.7 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 47426.2 | 57.624 | 62.350 | +1.05% | -0.01% | 0.53x | 0.0 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SOL/USD | 57.5 | 54.466 | 56.696 | +0.37% | +0.02% | 0.77x | 1.7 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7779 | 52.234 | 58.124 | +0.49% | +0.10% | 0.36x | 0.6 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0986 | 50.954 | 48.269 | +2.39% | +0.20% | 1.17x | 20.3 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0475841 | 50.765 | 51.208 | +0.64% | +0.12% | 0.90x | 3.4 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1455.26 | 49.294 | 58.087 | +0.45% | -0.06% | 0.15x | 0.1 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.616e-06 | 46.174 | 39.102 | +0.47% | +0.58% | 1.42x | 5.5 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.06928 | 41.868 | 47.305 | +3.22% | -0.79% | 0.85x | 13.0 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | WEAK 21/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.746 | 41.175 | 41.707 | +1.16% | +0.40% | 0.75x | 5.2 | 2026-12-12T02:50:18.759333+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 68.696 | 0.1313 | -0.30% | 0.38x |
| 2 | XBT/USD | 62.350 | 47426.2 | -0.01% | 0.53x |
| 3 | ZEC/USD | 60.090 | 723.85 | +0.19% | 1.08x |
| 4 | XRP/USD | 58.124 | 0.7779 | +0.10% | 0.36x |
| 5 | ETH/USD | 58.087 | 1455.26 | -0.06% | 0.15x |
| 6 | SOL/USD | 56.696 | 57.5 | +0.02% | 0.77x |
| 7 | SUI/USD | 56.684 | 0.5793 | +0.19% | 1.01x |
| 8 | XDG/USD | 51.208 | 0.0475841 | +0.12% | 0.90x |
| 9 | ENA/USD | 48.269 | 0.0986 | +0.20% | 1.17x |
| 10 | SYRUP/USD | 47.305 | 0.06928 | -0.79% | 0.85x |
| 11 | AVAX/USD | 41.707 | 5.746 | +0.40% | 0.75x |
| 12 | PEPE/USD | 39.102 | 3.616e-06 | +0.58% | 1.42x |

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

- Persisted scans: 3858; predictions: 36533; observations: 2334943.
- Matured sampled outcomes across 1/6/24/48h: 105266; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 766 (sampled only; not a success-rate estimate).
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

**Writer:** 48921003679 · **Generation:** 3858 · **Legacy run:** 48921003679
**Main quote time:** 2026-12-12T02:50:24.622543+00:00 · **Legacy report time:** 2026-12-12T02:51:07.554844+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 723.85 | 61.88 | +0.19% | 1.08x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 2 | PONS/USD | 0.1313 | 60.99 | -0.30% | 0.38x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 3 | SUI/USD ⭐ | 0.5793 | 57.70 | +0.19% | 1.01x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 47426.2 | 57.62 | -0.01% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SOL/USD | 57.5 | 54.47 | +0.02% | 0.77x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.7779 | 52.23 | +0.10% | 0.36x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | ENA/USD ⭐ | 0.0986 | 50.95 | +0.20% | 1.17x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 8 | XDG/USD | 0.0475841 | 50.76 | +0.12% | 0.90x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1455.26 | 49.29 | -0.06% | 0.15x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.616e-06 | 46.17 | +0.58% | 1.42x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 11 | SYRUP/USD | 0.06928 | 41.87 | -0.79% | 0.85x | WEAK 21/100 | EXTREME 86/100 | Do nothing |
| 12 | AVAX/USD | 5.746 | 41.17 | +0.40% | 0.75x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0986 | 58.96 | +0.20% | 1.17x | 2856 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD ⭐ | 724.42 | 58.24 | +0.19% | 1.08x | 26494 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5793 | 53.51 | +0.19% | 1.01x | 4895 | MODERATE 62/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, SUI/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

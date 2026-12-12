# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T04:36:27.536306+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48931004529
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 688841961f6abd5c5ed85cd5363d668e0d964f1b (atomic ledger/results publication)
**Ledger generation:** 3866 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.293 | 78.067 | 59.115 | +1.95% | +0.79% | 4.79x | 7.6 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47528.6 | 75.429 | 63.877 | +1.27% | +0.24% | 2.03x | 0.0 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1458.59 | 75.255 | 59.696 | +0.68% | +0.11% | 3.57x | 0.1 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.123913 | 73.456 | 52.947 | +0.44% | +1.10% | 4.05x | 5.3 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.102 | 67.636 | 77.408 | +5.92% | -0.68% | 0.36x | 19.6 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | SOL/USD | 57.84 | 66.586 | 60.856 | +0.96% | +0.21% | 1.47x | 1.7 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.661e-06 | 66.337 | 48.868 | +1.72% | +0.49% | 5.43x | 2.7 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77955 | 65.495 | 59.873 | +0.71% | +0.20% | 1.46x | 0.1 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5797 | 64.453 | 57.184 | +0.53% | +0.00% | 1.73x | 3.1 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZEC/USD | 732.91 | 60.300 | 67.796 | +2.23% | +0.29% | 0.10x | 5.6 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07041 | 58.710 | 57.086 | +4.90% | -0.79% | 1.56x | 17.1 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0477436 | 58.292 | 54.984 | +0.98% | +0.16% | 1.25x | 0.3 | 2026-12-12T04:36:19.384942+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 77.408 | 0.102 | -0.68% | 0.36x |
| 2 | ZEC/USD | 67.796 | 732.91 | +0.29% | 0.10x |
| 3 | XBT/USD | 63.877 | 47528.6 | +0.24% | 2.03x |
| 4 | SOL/USD | 60.856 | 57.84 | +0.21% | 1.47x |
| 5 | XRP/USD | 59.873 | 0.77955 | +0.20% | 1.46x |
| 6 | ETH/USD | 59.696 | 1458.59 | +0.11% | 3.57x |
| 7 | VVV/USD | 59.115 | 22.293 | +0.79% | 4.79x |
| 8 | NEAR/USD | 57.184 | 2.5797 | +0.00% | 1.73x |
| 9 | SYRUP/USD | 57.086 | 0.07041 | -0.79% | 1.56x |
| 10 | XDG/USD | 54.984 | 0.0477436 | +0.16% | 1.25x |
| 11 | XLM/USD | 52.947 | 0.123913 | +1.10% | 4.05x |
| 12 | PEPE/USD | 48.868 | 3.661e-06 | +0.49% | 5.43x |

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

- Persisted scans: 3866; predictions: 36629; observations: 2339751.
- Matured sampled outcomes across 1/6/24/48h: 105631; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 772 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48931004529 · **Generation:** 3866 · **Legacy run:** 48931004529
**Main quote time:** 2026-12-12T04:36:27.536306+00:00 · **Legacy report time:** 2026-12-12T04:37:07.841636+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.293 | 78.07 | +0.79% | 4.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47528.6 | 75.43 | +0.24% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1458.59 | 75.25 | +0.11% | 3.57x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.123913 | 73.46 | +1.10% | 4.05x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD | 0.102 | 67.64 | -0.68% | 0.36x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | SOL/USD ⭐ | 57.84 | 66.59 | +0.21% | 1.47x | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.661e-06 | 66.34 | +0.49% | 5.43x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD ⭐ | 0.77955 | 65.49 | +0.20% | 1.46x | STRONG 88/100 | HIGH 55/100 | Watch |
| 9 | NEAR/USD | 2.5797 | 64.45 | +0.00% | 1.73x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | ZEC/USD | 732.91 | 60.30 | +0.29% | 0.10x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | SYRUP/USD | 0.07041 | 58.71 | -0.79% | 1.56x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0477436 | 58.29 | +0.16% | 1.25x | MODERATE 64/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47519.2 | 71.82 | +0.24% | 2.03x | 156810 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1458.32 | 68.08 | +0.11% | 3.57x | 37751 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 22.293 | 67.94 | +0.79% | 4.79x | 8650 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.663e-06 | 67.27 | +0.49% | 5.43x | 3376 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77958 | 62.45 | +0.20% | 1.46x | 25324 | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD | 0.04756 | 61.86 | +0.40% | 1.00x | 5032 | MODERATE 66/100 | HIGH 67/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0477436 | 61.05 | +0.16% | 1.25x | 5477 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD ⭐ | 57.86 | 59.52 | +0.21% | 1.47x | 36968 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, XBT/USD, ETH/USD, SOL/USD, PEPE/USD, XRP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

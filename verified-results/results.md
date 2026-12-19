# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T06:26:54.765775+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50453648906
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 97c17e7ea44f4edb95beb81d6ea42f0ec5512e8e (atomic ledger/results publication)
**Ledger generation:** 4655 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03926 | 107.407 | 95.706 | +9.42% | +0.44% | 1.95x | 2.5 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 172.9921 | 87.510 | 90.127 | +5.34% | +0.45% | 0.51x | 4.5 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.139e-06 | 81.988 | 82.188 | +4.55% | +0.56% | 0.70x | 2.4 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2621 | 76.716 | 78.826 | +11.72% | +0.08% | 0.75x | 7.6 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1561.74 | 76.652 | 76.755 | +3.11% | -0.37% | 1.18x | 0.1 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0497252 | 75.510 | 72.972 | +3.83% | -0.08% | 1.29x | 0.6 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.01 | 74.312 | 82.317 | +4.02% | -0.32% | 0.36x | 1.7 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XLM/USD | 0.12082 | 68.832 | 70.226 | +2.35% | -0.14% | 0.93x | 2.5 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 46916.2 | 68.678 | 73.617 | +2.66% | -0.49% | 0.75x | 0.0 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4304 | 68.320 | 75.662 | +3.25% | -0.43% | 0.48x | 4.1 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6108 | 67.889 | 78.123 | +3.42% | -0.34% | 0.15x | 1.6 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79059 | 66.640 | 73.608 | +2.67% | -0.32% | 0.46x | 0.1 | 2026-12-19T06:26:46.862147+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.706 | 0.03926 | +0.44% | 1.95x |
| 2 | TAO/USD | 90.127 | 172.9921 | +0.45% | 0.51x |
| 3 | SOL/USD | 82.317 | 60.01 | -0.32% | 0.36x |
| 4 | PEPE/USD | 82.188 | 4.139e-06 | +0.56% | 0.70x |
| 5 | WLD/USD | 78.826 | 0.2621 | +0.08% | 0.75x |
| 6 | SUI/USD | 78.123 | 0.6108 | -0.34% | 0.15x |
| 7 | ETH/USD | 76.755 | 1561.74 | -0.37% | 1.18x |
| 8 | NEAR/USD | 75.662 | 2.4304 | -0.43% | 0.48x |
| 9 | XBT/USD | 73.617 | 46916.2 | -0.49% | 0.75x |
| 10 | XRP/USD | 73.608 | 0.79059 | -0.32% | 0.46x |
| 11 | XDG/USD | 72.972 | 0.0497252 | -0.08% | 1.29x |
| 12 | XLM/USD | 70.226 | 0.12082 | -0.14% | 0.93x |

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

- Persisted scans: 4655; predictions: 45724; observations: 2813049.
- Matured sampled outcomes across 1/6/24/48h: 135430; gap abstentions: 43579. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50453648906 · **Generation:** 4655 · **Legacy run:** 50453648906
**Main quote time:** 2026-12-19T06:26:54.765775+00:00 · **Legacy report time:** 2026-12-19T06:27:23.765889+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03926 | 107.41 | +0.44% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 172.9921 | 87.51 | +0.45% | 0.51x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEPE/USD | 4.139e-06 | 81.99 | +0.56% | 0.70x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | WLD/USD | 0.2621 | 76.72 | +0.08% | 0.75x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1561.74 | 76.65 | -0.37% | 1.18x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD | 0.0497252 | 75.51 | -0.08% | 1.29x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.01 | 74.31 | -0.32% | 0.36x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 8 | XLM/USD | 0.12082 | 68.83 | -0.14% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 46916.2 | 68.68 | -0.49% | 0.75x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | NEAR/USD | 2.4304 | 68.32 | -0.43% | 0.48x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.6108 | 67.89 | -0.34% | 0.15x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.79059 | 66.64 | -0.32% | 0.46x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03919 | 88.28 | +0.44% | 1.95x | 20794 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

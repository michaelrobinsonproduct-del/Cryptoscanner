# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:25:00.940290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48152437417
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da0bee8b2f08138d8b2d968751d99243980b382d (atomic ledger/results publication)
**Ledger generation:** 3449 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.93 | 95.533 | 94.721 | +7.94% | +0.27% | 0.95x | 10.6 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZEC/USD | 768.34 | 95.413 | 79.048 | +3.88% | +0.61% | 2.33x | 6.2 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 90.76 | 90.934 | 83.105 | +6.93% | +0.13% | 1.72x | 4.4 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.755e-06 | 78.371 | 76.463 | +4.60% | +0.56% | 0.91x | 5.3 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | HYPE/USD | 59.87 | 75.269 | 78.650 | +3.62% | +0.22% | 0.55x | 3.3 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 60.12 | 72.992 | 66.249 | +1.73% | +0.17% | 1.59x | 1.7 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024002 | 67.317 | 74.418 | +7.69% | -0.66% | 0.62x | 2.5 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XBT/USD | 47668.8 | 59.559 | 58.791 | +0.57% | +0.23% | 0.96x | 0.4 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00061051 | 59.026 | 66.174 | +10.79% | -0.92% | 0.75x | 23.0 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.7947 | 57.570 | 61.965 | +1.00% | +0.18% | 0.47x | 0.1 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 35.27 | 56.775 | 58.378 | +0.69% | -0.34% | 1.01x | 2.8 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0490731 | 54.137 | 62.484 | +1.10% | +0.16% | 0.08x | 0.4 | 2026-12-08T20:24:52.621156+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.721 | 340.93 | +0.27% | 0.95x |
| 2 | AAVE/USD | 83.105 | 90.76 | +0.13% | 1.72x |
| 3 | ZEC/USD | 79.048 | 768.34 | +0.61% | 2.33x |
| 4 | HYPE/USD | 78.650 | 59.87 | +0.22% | 0.55x |
| 5 | PEPE/USD | 76.463 | 3.755e-06 | +0.56% | 0.91x |
| 6 | SENT/USD | 74.418 | 0.024002 | -0.66% | 0.62x |
| 7 | SOL/USD | 66.249 | 60.12 | +0.17% | 1.59x |
| 8 | AKE/USD | 66.174 | 0.00061051 | -0.92% | 0.75x |
| 9 | XDG/USD | 62.484 | 0.0490731 | +0.16% | 0.08x |
| 10 | XRP/USD | 61.965 | 0.7947 | +0.18% | 0.47x |
| 11 | XBT/USD | 58.791 | 47668.8 | +0.23% | 0.96x |
| 12 | LTC/USD | 58.378 | 35.27 | -0.34% | 1.01x |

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

- Persisted scans: 3449; predictions: 32308; observations: 2091410.
- Matured sampled outcomes across 1/6/24/48h: 91867; gap abstentions: 34866. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48152437417 · **Generation:** 3449 · **Legacy run:** 48152437417
**Main quote time:** 2026-12-08T20:25:00.940290+00:00 · **Legacy report time:** 2026-12-08T20:25:31.611153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.93 | 95.53 | +0.27% | 0.95x | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | ZEC/USD ⭐ | 768.34 | 95.41 | +0.61% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD | 90.76 | 90.93 | +0.13% | 1.72x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.755e-06 | 78.37 | +0.56% | 0.91x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | HYPE/USD | 59.87 | 75.27 | +0.22% | 0.55x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 60.12 | 72.99 | +0.17% | 1.59x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | SENT/USD | 0.024002 | 67.32 | -0.66% | 0.62x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 8 | XBT/USD | 47668.8 | 59.56 | +0.23% | 0.96x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | AKE/USD | 0.00061051 | 59.03 | -0.92% | 0.75x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 10 | XRP/USD | 0.7947 | 57.57 | +0.18% | 0.47x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 35.27 | 56.77 | -0.34% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0490731 | 54.14 | +0.16% | 0.08x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 768.43 | 93.95 | +0.26% | 4.75x | 20988 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

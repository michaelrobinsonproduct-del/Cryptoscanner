# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T08:10:34.199961+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51541780904
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc1e4f9a92a58c44e6241fa1a0602571616dbf5b (atomic ledger/results publication)
**Ledger generation:** 5253 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47855.3 | 83.043 | 67.658 | +1.81% | +0.24% | 2.42x | 0.0 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 59.88 | 79.612 | 62.684 | +1.22% | +0.39% | 4.33x | 1.7 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.79183 | 75.869 | 70.433 | +2.27% | +0.53% | 1.28x | 0.9 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1558.15 | 74.830 | 69.946 | +2.20% | +0.56% | 1.21x | 1.0 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002908 | 74.184 | 65.443 | +4.15% | -0.10% | 1.93x | 10.3 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CC/USD | 0.08231 | 73.105 | 61.982 | +4.19% | +0.00% | 2.11x | 6.1 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | VVV/USD | 33.421 | 69.368 | 70.920 | +3.15% | -0.01% | 0.85x | 7.5 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 725.74 | 64.012 | 68.710 | +1.97% | -0.04% | 0.55x | 0.1 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0502812 | 60.269 | 62.635 | +1.09% | +0.56% | 0.48x | 0.0 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.31 | 58.152 | 65.681 | +1.73% | +0.26% | 0.12x | 2.9 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 171.0492 | 57.565 | 61.151 | +1.35% | +0.41% | 0.44x | 6.6 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03761 | 56.777 | 63.400 | +3.21% | -0.42% | 0.55x | 2.7 | 2026-12-24T08:10:28.324035+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.920 | 33.421 | -0.01% | 0.85x |
| 2 | XRP/USD | 70.433 | 0.79183 | +0.53% | 1.28x |
| 3 | ETH/USD | 69.946 | 1558.15 | +0.56% | 1.21x |
| 4 | ZEC/USD | 68.710 | 725.74 | -0.04% | 0.55x |
| 5 | XBT/USD | 67.658 | 47855.3 | +0.24% | 2.42x |
| 6 | HYPE/USD | 65.681 | 69.31 | +0.26% | 0.12x |
| 7 | PUMP/USD | 65.443 | 0.002908 | -0.10% | 1.93x |
| 8 | NIGHT/USD | 63.400 | 0.03761 | -0.42% | 0.55x |
| 9 | SOL/USD | 62.684 | 59.88 | +0.39% | 4.33x |
| 10 | XDG/USD | 62.635 | 0.0502812 | +0.56% | 0.48x |
| 11 | CC/USD | 61.982 | 0.08231 | +0.00% | 2.11x |
| 12 | TAO/USD | 61.151 | 171.0492 | +0.41% | 0.44x |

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

- Persisted scans: 5253; predictions: 50778; observations: 3172372.
- Matured sampled outcomes across 1/6/24/48h: 149931; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51541780904 · **Generation:** 5253 · **Legacy run:** 51541780904
**Main quote time:** 2026-12-24T08:10:34.199961+00:00 · **Legacy report time:** 2026-12-24T08:11:32.677073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47855.3 | 83.04 | +0.24% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.88 | 79.61 | +0.39% | 4.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.79183 | 75.87 | +0.53% | 1.28x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1558.15 | 74.83 | +0.56% | 1.21x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | PUMP/USD | 0.002908 | 74.18 | -0.10% | 1.93x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | CC/USD | 0.08231 | 73.11 | +0.00% | 2.11x | STRONG 82/100 | HIGH 60/100 | Watch |
| 7 | VVV/USD | 33.421 | 69.37 | -0.01% | 0.85x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 725.74 | 64.01 | -0.04% | 0.55x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0502812 | 60.27 | +0.56% | 0.48x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 69.31 | 58.15 | +0.26% | 0.12x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 171.0492 | 57.57 | +0.41% | 0.44x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.03761 | 56.78 | -0.42% | 0.55x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1559.48 | 81.88 | +0.56% | 1.21x | 44400 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79198 | 81.40 | +0.53% | 1.28x | 21395 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 47896.8 | 81.13 | +0.24% | 2.42x | 138175 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD | 4.4982 | 78.35 | +0.77% | 12.40x | 3637 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD | 5.175 | 75.31 | +0.76% | 6.08x | 2407 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 59.92 | 73.23 | +0.39% | 4.33x | 29943 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, SOL/USD, XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T13:20:41.846615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47828404160
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fa8fb94a3f6e72fa0e39b79c3f6496bc5d0cd5ee (atomic ledger/results publication)
**Ledger generation:** 3393 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 316.41 | 86.538 | 91.668 | +6.10% | +0.54% | 0.22x | 12.0 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.635e-06 | 85.436 | 76.013 | +3.59% | +0.69% | 1.60x | 8.2 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.122765 | 70.469 | 66.351 | +2.60% | +0.56% | 1.13x | 5.8 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78808 | 68.048 | 72.118 | +2.45% | -0.15% | 0.67x | 0.1 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1459.63 | 62.274 | 69.120 | +2.02% | -0.33% | 0.48x | 0.1 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0491317 | 61.904 | 54.166 | +0.27% | -0.24% | 1.89x | 5.5 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.265685 | 61.897 | 57.872 | +0.71% | -0.08% | 1.44x | 3.4 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.129898 | 58.380 | 56.047 | +0.78% | -0.10% | 1.28x | 8.9 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 39/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 46617.3 | 56.605 | 58.483 | +0.50% | -0.60% | 1.11x | 0.0 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 61.44 | 53.173 | 57.505 | +0.47% | -0.16% | 0.65x | 1.6 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BCH/USD | 185.12 | 51.796 | 55.972 | +2.62% | +0.50% | 0.33x | 4.9 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | A/USD | 0.05492 | 46.732 | 54.892 | +5.64% | +0.13% | 0.12x | 30.9 | 2026-12-07T13:20:33.071372+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.668 | 316.41 | +0.54% | 0.22x |
| 2 | PEPE/USD | 76.013 | 3.635e-06 | +0.69% | 1.60x |
| 3 | XRP/USD | 72.118 | 0.78808 | -0.15% | 0.67x |
| 4 | ETH/USD | 69.120 | 1459.63 | -0.33% | 0.48x |
| 5 | XLM/USD | 66.351 | 0.122765 | +0.56% | 1.13x |
| 6 | XBT/USD | 58.483 | 46617.3 | -0.60% | 1.11x |
| 7 | TRX/USD | 57.872 | 0.265685 | -0.08% | 1.44x |
| 8 | SOL/USD | 57.505 | 61.44 | -0.16% | 0.65x |
| 9 | ADA/USD | 56.047 | 0.129898 | -0.10% | 1.28x |
| 10 | BCH/USD | 55.972 | 185.12 | +0.50% | 0.33x |
| 11 | A/USD | 54.892 | 0.05492 | +0.13% | 0.12x |
| 12 | XDG/USD | 54.166 | 0.0491317 | -0.24% | 1.89x |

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

- Persisted scans: 3393; predictions: 31640; observations: 2058008.
- Matured sampled outcomes across 1/6/24/48h: 89963; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47828404160 · **Generation:** 3393 · **Legacy run:** 47828404160
**Main quote time:** 2026-12-07T13:20:41.846615+00:00 · **Legacy report time:** 2026-12-07T13:21:16.552515+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 316.41 | 86.54 | +0.54% | 0.22x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.635e-06 | 85.44 | +0.69% | 1.60x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.122765 | 70.47 | +0.56% | 1.13x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.78808 | 68.05 | -0.15% | 0.67x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD | 1459.63 | 62.27 | -0.33% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0491317 | 61.90 | -0.24% | 1.89x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.265685 | 61.90 | -0.08% | 1.44x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.129898 | 58.38 | -0.10% | 1.28x | WEAK 39/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 46617.3 | 56.61 | -0.60% | 1.11x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 61.44 | 53.17 | -0.16% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BCH/USD | 185.12 | 51.80 | +0.50% | 0.33x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | A/USD | 0.05492 | 46.73 | +0.13% | 0.12x | WEAK 33/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD | 0.00339 | 90.08 | +0.56% | 7.36x | 2898 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.638e-06 | 89.58 | +0.69% | 1.60x | 10472 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.122565 | 73.31 | +0.56% | 1.13x | 9568 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | KAS/USD | 0.02702 | 72.02 | +0.07% | 1.22x | 7324 | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** PEPE/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

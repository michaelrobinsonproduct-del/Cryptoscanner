# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:17:56.553192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47798137223
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bf5accc42922261dafd91cf4554867e92fc35dd3 (atomic ledger/results publication)
**Ledger generation:** 3375 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.81336 | 111.558 | 94.818 | +5.74% | +0.35% | 9.89x | 0.7 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 318.02 | 84.234 | 88.844 | +6.64% | -0.59% | 0.83x | 22.3 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | ETH/USD | 1496.61 | 82.406 | 86.279 | +4.61% | -0.33% | 0.78x | 1.9 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TRX/USD | 0.26693 | 78.334 | 62.339 | +1.18% | +0.20% | 2.89x | 1.4 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.663e-06 | 76.029 | 82.992 | +4.39% | +0.03% | 0.29x | 5.5 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 24.708 | 73.788 | 83.014 | +5.29% | -0.21% | 0.18x | 6.9 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XBT/USD | 47921.6 | 72.067 | 78.166 | +3.31% | -0.25% | 0.51x | 0.0 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 62.61 | 71.898 | 70.915 | +2.39% | -0.05% | 1.12x | 1.6 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0502639 | 69.495 | 71.270 | +2.58% | -0.22% | 0.93x | 3.6 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.122469 | 66.533 | 68.605 | +2.35% | -0.12% | 0.85x | 3.7 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1002 | 66.119 | 70.779 | +7.05% | -0.89% | 0.98x | 10.0 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5997 | 65.524 | 68.965 | +2.23% | -0.05% | 0.68x | 3.3 | 2026-12-07T10:17:49.129834+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 94.818 | 0.81336 | +0.35% | 9.89x |
| 2 | XMR/USD | 88.844 | 318.02 | -0.59% | 0.83x |
| 3 | ETH/USD | 86.279 | 1496.61 | -0.33% | 0.78x |
| 4 | VVV/USD | 83.014 | 24.708 | -0.21% | 0.18x |
| 5 | PEPE/USD | 82.992 | 3.663e-06 | +0.03% | 0.29x |
| 6 | XBT/USD | 78.166 | 47921.6 | -0.25% | 0.51x |
| 7 | XDG/USD | 71.270 | 0.0502639 | -0.22% | 0.93x |
| 8 | SOL/USD | 70.915 | 62.61 | -0.05% | 1.12x |
| 9 | PONS/USD | 70.779 | 0.1002 | -0.89% | 0.98x |
| 10 | SUI/USD | 68.965 | 0.5997 | -0.05% | 0.68x |
| 11 | XLM/USD | 68.605 | 0.122469 | -0.12% | 0.85x |
| 12 | TRX/USD | 62.339 | 0.26693 | +0.20% | 2.89x |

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

- Persisted scans: 3375; predictions: 31424; observations: 2047064.
- Matured sampled outcomes across 1/6/24/48h: 89129; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47798137223 · **Generation:** 3375 · **Legacy run:** 47798137223
**Main quote time:** 2026-12-07T10:17:56.553192+00:00 · **Legacy report time:** 2026-12-07T10:18:30.127389+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.81336 | 111.56 | +0.35% | 9.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 318.02 | 84.23 | -0.59% | 0.83x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 3 | ETH/USD | 1496.61 | 82.41 | -0.33% | 0.78x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 4 | TRX/USD | 0.26693 | 78.33 | +0.20% | 2.89x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 3.663e-06 | 76.03 | +0.03% | 0.29x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD | 24.708 | 73.79 | -0.21% | 0.18x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 47921.6 | 72.07 | -0.25% | 0.51x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 62.61 | 71.90 | -0.05% | 1.12x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | XDG/USD | 0.0502639 | 69.49 | -0.22% | 0.93x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.122469 | 66.53 | -0.12% | 0.85x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | PONS/USD | 0.1002 | 66.12 | -0.89% | 0.98x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |
| 12 | SUI/USD | 0.5997 | 65.52 | -0.05% | 0.68x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.81337 | 100.00 | +0.35% | 9.89x | 48089 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEAQ/USD | 0.02205 | 76.80 | +0.97% | 1.87x | 4203 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

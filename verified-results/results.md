# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T11:58:28.314955+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47814703496
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3101d2032a4fdc0dae51de0ac28d8829e8f1f43c (atomic ledger/results publication)
**Ledger generation:** 3384 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 312.77 | 94.080 | 80.494 | +4.88% | -0.28% | 4.83x | 17.3 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | WELL/USD | 0.002151 | 91.329 | 74.621 | +7.82% | +5.00% | 0.17x | 4.7 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | STRONG 76/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | PEPE/USD | 3.637e-06 | 90.343 | 79.159 | +3.65% | -0.76% | 7.66x | 2.8 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1478.86 | 82.171 | 77.549 | +3.37% | -0.46% | 1.69x | 2.0 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0498855 | 77.938 | 66.191 | +1.81% | -0.65% | 5.41x | 3.0 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80035 | 77.580 | 82.598 | +4.05% | -0.64% | 0.82x | 1.5 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.123542 | 76.194 | 74.220 | +3.25% | +0.06% | 1.17x | 5.1 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BCH/USD | 187.59 | 76.019 | 65.126 | +3.99% | -0.22% | 2.20x | 8.0 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 47595.2 | 73.209 | 73.240 | +2.61% | -0.53% | 1.26x | 0.0 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 156.3577 | 73.108 | 59.075 | +0.77% | -0.19% | 2.60x | 2.6 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5921 | 70.820 | 60.720 | +0.94% | -0.34% | 2.18x | 1.7 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 62.28 | 68.169 | 67.133 | +1.85% | -0.21% | 1.21x | 1.6 | 2026-12-07T11:58:21.625137+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 82.598 | 0.80035 | -0.64% | 0.82x |
| 2 | XMR/USD | 80.494 | 312.77 | -0.28% | 4.83x |
| 3 | PEPE/USD | 79.159 | 3.637e-06 | -0.76% | 7.66x |
| 4 | ETH/USD | 77.549 | 1478.86 | -0.46% | 1.69x |
| 5 | WELL/USD | 74.621 | 0.002151 | +5.00% | 0.17x |
| 6 | XLM/USD | 74.220 | 0.123542 | +0.06% | 1.17x |
| 7 | XBT/USD | 73.240 | 47595.2 | -0.53% | 1.26x |
| 8 | SOL/USD | 67.133 | 62.28 | -0.21% | 1.21x |
| 9 | XDG/USD | 66.191 | 0.0498855 | -0.65% | 5.41x |
| 10 | BCH/USD | 65.126 | 187.59 | -0.22% | 2.20x |
| 11 | SUI/USD | 60.720 | 0.5921 | -0.34% | 2.18x |
| 12 | TAO/USD | 59.075 | 156.3577 | -0.19% | 2.60x |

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

- Persisted scans: 3384; predictions: 31532; observations: 2052536.
- Matured sampled outcomes across 1/6/24/48h: 89609; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47814703496 · **Generation:** 3384 · **Legacy run:** 47814703496
**Main quote time:** 2026-12-07T11:58:28.314955+00:00 · **Legacy report time:** 2026-12-07T11:59:08.576931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 312.77 | 94.08 | -0.28% | 4.83x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | WELL/USD | 0.002151 | 91.33 | +5.00% | 0.17x | STRONG 76/100 | EXTREME 85/100 | Do nothing |
| 3 | PEPE/USD | 3.637e-06 | 90.34 | -0.76% | 7.66x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1478.86 | 82.17 | -0.46% | 1.69x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0498855 | 77.94 | -0.65% | 5.41x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.80035 | 77.58 | -0.64% | 0.82x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD ⭐ | 0.123542 | 76.19 | +0.06% | 1.17x | STRONG 73/100 | HIGH 62/100 | Watch |
| 8 | BCH/USD | 187.59 | 76.02 | -0.22% | 2.20x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 47595.2 | 73.21 | -0.53% | 1.26x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 156.3577 | 73.11 | -0.19% | 2.60x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.5921 | 70.82 | -0.34% | 2.18x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 62.28 | 68.17 | -0.21% | 1.21x | WEAK 44/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.123542 | 78.90 | +0.06% | 1.17x | 10508 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

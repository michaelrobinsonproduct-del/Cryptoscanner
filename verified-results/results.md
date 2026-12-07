# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:03:13.952580+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47885322401
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 913fd0bc9850c4d97e12545cdae9d361117df75e (atomic ledger/results publication)
**Ledger generation:** 3421 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 313.86 | 101.890 | 86.426 | +5.24% | +0.51% | 2.29x | 10.5 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.602 | 83.592 | 79.422 | +4.84% | +0.32% | 1.26x | 9.8 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.613e-06 | 74.357 | 71.593 | +2.96% | +0.14% | 1.21x | 8.3 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4733 | 72.701 | 65.605 | +6.07% | -0.43% | 1.93x | 21.8 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | XBT/USD | 47371 | 67.338 | 69.857 | +2.12% | -0.53% | 1.02x | 0.0 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78892 | 62.797 | 72.883 | +2.56% | -0.41% | 0.20x | 0.1 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122679 | 61.343 | 66.575 | +2.52% | -0.39% | 0.67x | 4.4 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02578 | 60.568 | 72.349 | +10.08% | -0.43% | 0.04x | 15.4 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.04559 | 59.889 | 44.889 | +0.46% | +0.00% | 5.32x | 2.2 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1451.01 | 58.673 | 64.903 | +1.42% | -0.55% | 0.65x | 0.1 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BCH/USD | 184.83 | 57.618 | 55.998 | +2.46% | +0.17% | 1.08x | 6.5 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 34.9 | 50.422 | 56.573 | +0.63% | -0.29% | 0.53x | 5.7 | 2026-12-07T18:03:05.280667+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.426 | 313.86 | +0.51% | 2.29x |
| 2 | VVV/USD | 79.422 | 24.602 | +0.32% | 1.26x |
| 3 | XRP/USD | 72.883 | 0.78892 | -0.41% | 0.20x |
| 4 | XPL/USD | 72.349 | 0.02578 | -0.43% | 0.04x |
| 5 | PEPE/USD | 71.593 | 3.613e-06 | +0.14% | 1.21x |
| 6 | XBT/USD | 69.857 | 47371 | -0.53% | 1.02x |
| 7 | XLM/USD | 66.575 | 0.122679 | -0.39% | 0.67x |
| 8 | PEARL/USD | 65.605 | 1.4733 | -0.43% | 1.93x |
| 9 | ETH/USD | 64.903 | 1451.01 | -0.55% | 0.65x |
| 10 | LTC/USD | 56.573 | 34.9 | -0.29% | 0.53x |
| 11 | BCH/USD | 55.998 | 184.83 | +0.17% | 1.08x |
| 12 | NIGHT/USD | 44.889 | 0.04559 | +0.00% | 5.32x |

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

- Persisted scans: 3421; predictions: 31976; observations: 2074842.
- Matured sampled outcomes across 1/6/24/48h: 91231; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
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

**Writer:** 47885322401 · **Generation:** 3421 · **Legacy run:** 47885322401
**Main quote time:** 2026-12-07T18:03:13.952580+00:00 · **Legacy report time:** 2026-12-07T18:03:44.183873+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 313.86 | 101.89 | +0.51% | 2.29x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.602 | 83.59 | +0.32% | 1.26x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.613e-06 | 74.36 | +0.14% | 1.21x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | PEARL/USD | 1.4733 | 72.70 | -0.43% | 1.93x | MODERATE 46/100 | VERY_HIGH 78/100 | Watch |
| 5 | XBT/USD | 47371 | 67.34 | -0.53% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.78892 | 62.80 | -0.41% | 0.20x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | XLM/USD | 0.122679 | 61.34 | -0.39% | 0.67x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | XPL/USD | 0.02578 | 60.57 | -0.43% | 0.04x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 9 | NIGHT/USD | 0.04559 | 59.89 | +0.00% | 5.32x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD | 1451.01 | 58.67 | -0.55% | 0.65x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BCH/USD | 184.83 | 57.62 | +0.17% | 1.08x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 34.9 | 50.42 | -0.29% | 0.53x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 313.75 | 97.77 | +0.51% | 2.29x | 13141 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02228 | 86.67 | +5.30% | 2.09x | 5353 | STRONG 83/100 | EXTREME 87/100 | Do nothing |
| 3 | VVV/USD ⭐ | 24.594 | 84.24 | +0.32% | 1.26x | 8999 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.614e-06 | 78.08 | +0.14% | 1.21x | 9082 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, VVV/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

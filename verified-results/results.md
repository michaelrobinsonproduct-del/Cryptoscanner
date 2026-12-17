# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T07:06:57.246507+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49996652019
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e2f8cc8ee883a06aad18afd4ee4bc8e1d4845ea (atomic ledger/results publication)
**Ledger generation:** 4468 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 92.36 | 105.718 | 89.742 | +7.02% | +0.20% | 5.06x | 5.4 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XLM/USD | 0.118202 | 99.871 | 81.883 | +4.22% | +0.60% | 9.19x | 5.2 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LINK/USD | 7.36439 | 95.386 | 94.320 | +5.87% | +0.10% | 1.06x | 3.5 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ADA/USD | 0.124665 | 91.500 | 77.061 | +3.50% | -0.11% | 3.63x | 4.7 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.547 | 86.939 | 79.876 | +3.81% | +0.02% | 1.70x | 3.7 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 45095 | 84.310 | 72.721 | +2.53% | -0.28% | 2.30x | 0.0 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1405.05 | 79.062 | 78.785 | +3.40% | -0.17% | 1.11x | 0.1 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TAO/USD | 157.4676 | 75.757 | 80.983 | +4.13% | -0.27% | 0.61x | 5.4 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.06795 | 75.191 | 80.939 | +8.11% | -0.51% | 0.68x | 10.3 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.757e-06 | 73.531 | 74.659 | +3.41% | -1.39% | 1.58x | 5.3 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.1077 | 72.875 | 81.936 | +5.28% | -0.19% | 0.19x | 9.3 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75444 | 72.196 | 75.674 | +2.96% | +0.14% | 0.58x | 0.1 | 2026-12-17T07:06:48.852650+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 94.320 | 7.36439 | +0.10% | 1.06x |
| 2 | AAVE/USD | 89.742 | 92.36 | +0.20% | 5.06x |
| 3 | ENA/USD | 81.936 | 0.1077 | -0.19% | 0.19x |
| 4 | XLM/USD | 81.883 | 0.118202 | +0.60% | 9.19x |
| 5 | TAO/USD | 80.983 | 157.4676 | -0.27% | 0.61x |
| 6 | FARTCOIN/USD | 80.939 | 0.06795 | -0.51% | 0.68x |
| 7 | SUI/USD | 79.876 | 0.547 | +0.02% | 1.70x |
| 8 | ETH/USD | 78.785 | 1405.05 | -0.17% | 1.11x |
| 9 | ADA/USD | 77.061 | 0.124665 | -0.11% | 3.63x |
| 10 | XRP/USD | 75.674 | 0.75444 | +0.14% | 0.58x |
| 11 | PEPE/USD | 74.659 | 3.757e-06 | -1.39% | 1.58x |
| 12 | XBT/USD | 72.721 | 45095 | -0.28% | 2.30x |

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

- Persisted scans: 4468; predictions: 43488; observations: 2700921.
- Matured sampled outcomes across 1/6/24/48h: 128188; gap abstentions: 40878. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49996652019 · **Generation:** 4468 · **Legacy run:** 49996652019
**Main quote time:** 2026-12-17T07:06:57.246507+00:00 · **Legacy report time:** 2026-12-17T07:07:26.097209+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 92.36 | 105.72 | +0.20% | 5.06x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD ⭐ | 0.118202 | 99.87 | +0.60% | 9.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.36439 | 95.39 | +0.10% | 1.06x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD | 0.124665 | 91.50 | -0.11% | 3.63x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.547 | 86.94 | +0.02% | 1.70x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 45095 | 84.31 | -0.28% | 2.30x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1405.05 | 79.06 | -0.17% | 1.11x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 8 | TAO/USD | 157.4676 | 75.76 | -0.27% | 0.61x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 9 | FARTCOIN/USD | 0.06795 | 75.19 | -0.51% | 0.68x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 10 | PEPE/USD | 3.757e-06 | 73.53 | -1.39% | 1.58x | MODERATE 57/100 | HIGH 65/100 | Do nothing |
| 11 | ENA/USD | 0.1077 | 72.88 | -0.19% | 0.19x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.75444 | 72.20 | +0.14% | 0.58x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.118299 | 100.00 | +0.60% | 9.19x | 9654 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 92.36 | 93.22 | +0.20% | 5.06x | 6646 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 7.36439 | 86.76 | +0.10% | 1.06x | 7450 | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.04551 | 86.27 | +0.06% | 1.09x | 8792 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** AAVE/USD, XLM/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

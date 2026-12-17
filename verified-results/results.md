# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T06:00:14.240320+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49987462359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ff8ed270d7a404e68440eee3208b86e70cc1b10e (atomic ledger/results publication)
**Ledger generation:** 4463 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FARTCOIN/USD | 0.0676 | 98.288 | 78.811 | +7.56% | +0.90% | 5.09x | 13.4 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 90.41 | 91.766 | 75.493 | +4.76% | +0.25% | 37.64x | 5.5 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.842e-06 | 91.671 | 89.841 | +5.75% | +0.58% | 0.90x | 7.8 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TAO/USD | 157.3153 | 90.668 | 76.937 | +4.03% | +0.76% | 2.00x | 9.8 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 7.38859 | 90.535 | 93.867 | +6.22% | +0.29% | 0.52x | 9.0 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.543 | 89.988 | 74.064 | +3.06% | +0.18% | 5.38x | 3.7 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1085 | 79.089 | 82.576 | +6.06% | +0.37% | 0.47x | 18.5 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.58 | 77.615 | 76.711 | +3.21% | +0.17% | 1.01x | 1.5 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DOT/USD | 0.55 | 77.458 | 60.239 | +3.05% | +0.51% | 2.47x | 1.8 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XBT/USD | 45037 | 77.128 | 71.798 | +2.40% | +0.04% | 1.51x | 0.0 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SOL/USD | 55.62 | 76.539 | 73.104 | +2.71% | -0.02% | 1.35x | 1.8 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1401.5 | 74.378 | 76.956 | +3.14% | -0.11% | 0.80x | 0.1 | 2026-12-17T06:00:06.168463+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 93.867 | 7.38859 | +0.29% | 0.52x |
| 2 | PEPE/USD | 89.841 | 3.842e-06 | +0.58% | 0.90x |
| 3 | ENA/USD | 82.576 | 0.1085 | +0.37% | 0.47x |
| 4 | FARTCOIN/USD | 78.811 | 0.0676 | +0.90% | 5.09x |
| 5 | ETH/USD | 76.956 | 1401.5 | -0.11% | 0.80x |
| 6 | TAO/USD | 76.937 | 157.3153 | +0.76% | 2.00x |
| 7 | HYPE/USD | 76.711 | 65.58 | +0.17% | 1.01x |
| 8 | AAVE/USD | 75.493 | 90.41 | +0.25% | 37.64x |
| 9 | SUI/USD | 74.064 | 0.543 | +0.18% | 5.38x |
| 10 | SOL/USD | 73.104 | 55.62 | -0.02% | 1.35x |
| 11 | XBT/USD | 71.798 | 45037 | +0.04% | 1.51x |
| 12 | DOT/USD | 60.239 | 0.55 | +0.51% | 2.47x |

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

- Persisted scans: 4463; predictions: 43428; observations: 2697916.
- Matured sampled outcomes across 1/6/24/48h: 128004; gap abstentions: 40803. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49987462359 · **Generation:** 4463 · **Legacy run:** 49987462359
**Main quote time:** 2026-12-17T06:00:14.240320+00:00 · **Legacy report time:** 2026-12-17T06:00:40.178123+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.0676 | 98.29 | +0.90% | 5.09x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 90.41 | 91.77 | +0.25% | 37.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD | 3.842e-06 | 91.67 | +0.58% | 0.90x | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD ⭐ | 157.3153 | 90.67 | +0.76% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD | 7.38859 | 90.54 | +0.29% | 0.52x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD ⭐ | 0.543 | 89.99 | +0.18% | 5.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD | 0.1085 | 79.09 | +0.37% | 0.47x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD ⭐ | 65.58 | 77.62 | +0.17% | 1.01x | STRONG 74/100 | HIGH 62/100 | Watch |
| 9 | DOT/USD ⭐ | 0.55 | 77.46 | +0.51% | 2.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XBT/USD | 45037 | 77.13 | +0.04% | 1.51x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | SOL/USD | 55.62 | 76.54 | -0.02% | 1.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1401.5 | 74.38 | -0.11% | 0.80x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 157.3621 | 92.46 | +0.76% | 2.00x | 7596 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5425 | 88.45 | +0.18% | 5.38x | 7951 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | AAVE/USD ⭐ | 90.41 | 87.72 | +0.25% | 37.64x | 5765 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 65.53 | 87.06 | +0.17% | 1.01x | 16595 | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | FARTCOIN/USD ⭐ | 0.06758 | 86.96 | +0.90% | 5.09x | 4216 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | DOT/USD ⭐ | 0.55 | 83.50 | +0.51% | 2.47x | 12834 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD | 0.116633 | 81.10 | +0.12% | 1.02x | 9500 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | CC/USD | 0.07449 | 80.92 | +0.62% | 1.47x | 5818 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** FARTCOIN/USD, AAVE/USD, TAO/USD, SUI/USD, HYPE/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

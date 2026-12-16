# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T12:39:46.096327+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49797769799
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76e726ab9bf2e1cfc605f9e3cc77cc34982a459e (atomic ledger/results publication)
**Ledger generation:** 4381 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.815 | 86.817 | 75.496 | +7.52% | +0.78% | 1.74x | 8.6 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 150.5482 | 85.727 | 80.567 | +4.25% | +0.62% | 1.20x | 8.4 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0996 | 83.770 | 61.171 | +3.32% | +1.52% | 4.26x | 10.1 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 63.85 | 76.369 | 73.974 | +2.93% | +0.64% | 0.92x | 3.1 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.7304 | 71.696 | 72.920 | +7.58% | +1.31% | 0.22x | 12.3 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SOL/USD | 55.45 | 71.655 | 62.143 | +1.15% | +0.42% | 1.74x | 1.8 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | VVV/USD | 24.136 | 71.486 | 85.364 | +4.86% | -1.56% | 0.39x | 0.4 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XMR/USD | 356.85 | 68.339 | 64.220 | +2.16% | +1.02% | 0.90x | 11.8 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.577 | 66.339 | 49.001 | +1.58% | +0.47% | 6.70x | 5.4 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5387 | 49.425 | 40.947 | +0.96% | +0.75% | 1.47x | 5.6 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.6322 | 46.033 | 47.600 | +1.71% | -0.02% | 0.86x | 4.9 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.281262 | 45.944 | 46.386 | +0.90% | +0.10% | 0.91x | 0.9 | 2026-12-16T12:39:39.905977+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 85.364 | 24.136 | -1.56% | 0.39x |
| 2 | TAO/USD | 80.567 | 150.5482 | +0.62% | 1.20x |
| 3 | TRUMP/USD | 75.496 | 0.815 | +0.78% | 1.74x |
| 4 | HYPE/USD | 73.974 | 63.85 | +0.64% | 0.92x |
| 5 | PIEVERSE/USD | 72.920 | 4.7304 | +1.31% | 0.22x |
| 6 | XMR/USD | 64.220 | 356.85 | +1.02% | 0.90x |
| 7 | SOL/USD | 62.143 | 55.45 | +0.42% | 1.74x |
| 8 | ENA/USD | 61.171 | 0.0996 | +1.52% | 4.26x |
| 9 | AVAX/USD | 49.001 | 5.577 | +0.47% | 6.70x |
| 10 | PEARL/USD | 47.600 | 1.6322 | -0.02% | 0.86x |
| 11 | TRX/USD | 46.386 | 0.281262 | +0.10% | 0.91x |
| 12 | DOT/USD | 40.947 | 0.5387 | +0.75% | 1.47x |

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

- Persisted scans: 4381; predictions: 42466; observations: 2648634.
- Matured sampled outcomes across 1/6/24/48h: 124781; gap abstentions: 39788. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49797769799 · **Generation:** 4381 · **Legacy run:** 49797769799
**Main quote time:** 2026-12-16T12:39:46.096327+00:00 · **Legacy report time:** 2026-12-16T12:40:13.577173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.815 | 86.82 | +0.78% | 1.74x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 150.5482 | 85.73 | +0.62% | 1.20x | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD | 0.0996 | 83.77 | +1.52% | 4.26x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | HYPE/USD | 63.85 | 76.37 | +0.64% | 0.92x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | PIEVERSE/USD | 4.7304 | 71.70 | +1.31% | 0.22x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 6 | SOL/USD | 55.45 | 71.66 | +0.42% | 1.74x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 7 | VVV/USD | 24.136 | 71.49 | -1.56% | 0.39x | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XMR/USD | 356.85 | 68.34 | +1.02% | 0.90x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 9 | AVAX/USD | 5.577 | 66.34 | +0.47% | 6.70x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | DOT/USD | 0.5387 | 49.42 | +0.75% | 1.47x | STRONG 70/100 | HIGH 55/100 | Watch |
| 11 | PEARL/USD | 1.6322 | 46.03 | -0.02% | 0.86x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | TRX/USD | 0.281262 | 45.94 | +0.10% | 0.91x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.6084 | 88.37 | +0.05% | 1.02x | 7696 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8156 | 74.93 | +0.10% | 1.37x | 5624 | STRONG 82/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TRUMP/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

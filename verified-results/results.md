# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T13:28:43.719062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49550425652
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 819a97403c203339bb0b2556317037a44aaccec3 (atomic ledger/results publication)
**Ledger generation:** 4249 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.5424 | 88.814 | 71.551 | +6.06% | +0.45% | 5.13x | 13.6 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09833 | 79.823 | 94.937 | +8.05% | -1.41% | 0.19x | 8.1 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.03588 | 77.352 | 76.660 | +4.27% | +0.03% | 1.06x | 5.6 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | MON/USD | 0.00776 | 72.154 | 79.445 | +6.74% | -0.64% | 0.59x | 12.9 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | TAO/USD | 148.5974 | 71.931 | 73.879 | +2.95% | -0.34% | 0.97x | 3.6 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | INJ/USD | 4.841 | 70.304 | 70.316 | +4.72% | +0.12% | 0.94x | 10.3 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BNB/USD | 436.15 | 69.862 | 53.662 | +0.31% | +0.24% | 35.58x | 5.5 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.26 | 68.910 | 68.791 | +2.20% | -0.45% | 1.24x | 3.2 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.122085 | 66.001 | 68.463 | +3.72% | +0.12% | 0.69x | 9.5 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1434 | 65.111 | 68.916 | +6.94% | -0.63% | 0.93x | 13.9 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | SOL/USD | 56.36 | 64.227 | 60.505 | +0.91% | +0.04% | 1.35x | 1.8 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1403.01 | 62.272 | 64.805 | +1.41% | +0.05% | 0.72x | 0.1 | 2026-12-15T13:28:37.668621+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.937 | 0.09833 | -1.41% | 0.19x |
| 2 | MON/USD | 79.445 | 0.00776 | -0.64% | 0.59x |
| 3 | NIGHT/USD | 76.660 | 0.03588 | +0.03% | 1.06x |
| 4 | TAO/USD | 73.879 | 148.5974 | -0.34% | 0.97x |
| 5 | PEARL/USD | 71.551 | 1.5424 | +0.45% | 5.13x |
| 6 | INJ/USD | 70.316 | 4.841 | +0.12% | 0.94x |
| 7 | PONS/USD | 68.916 | 0.1434 | -0.63% | 0.93x |
| 8 | HYPE/USD | 68.791 | 62.26 | -0.45% | 1.24x |
| 9 | ADA/USD | 68.463 | 0.122085 | +0.12% | 0.69x |
| 10 | ETH/USD | 64.805 | 1403.01 | +0.05% | 0.72x |
| 11 | SOL/USD | 60.505 | 56.36 | +0.04% | 1.35x |
| 12 | BNB/USD | 53.662 | 436.15 | +0.24% | 35.58x |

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

- Persisted scans: 4249; predictions: 40900; observations: 2569958.
- Matured sampled outcomes across 1/6/24/48h: 121673; gap abstentions: 37397. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49550425652 · **Generation:** 4249 · **Legacy run:** 49550425652
**Main quote time:** 2026-12-15T13:28:43.719062+00:00 · **Legacy report time:** 2026-12-15T13:29:14.072020+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5424 | 88.81 | +0.45% | 5.13x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD | 0.09833 | 79.82 | -1.41% | 0.19x | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | NIGHT/USD | 0.03588 | 77.35 | +0.03% | 1.06x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | MON/USD | 0.00776 | 72.15 | -0.64% | 0.59x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | TAO/USD | 148.5974 | 71.93 | -0.34% | 0.97x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | INJ/USD | 4.841 | 70.30 | +0.12% | 0.94x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 7 | BNB/USD | 436.15 | 69.86 | +0.24% | 35.58x | STRONG 90/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 62.26 | 68.91 | -0.45% | 1.24x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.122085 | 66.00 | +0.12% | 0.69x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | PONS/USD | 0.1434 | 65.11 | -0.63% | 0.93x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 11 | SOL/USD | 56.36 | 64.23 | +0.04% | 1.35x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD | 1403.01 | 62.27 | +0.05% | 0.72x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5398 | 82.94 | +0.45% | 5.13x | 7029 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CC/USD | 0.07324 | 77.64 | +0.61% | 1.27x | 6058 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

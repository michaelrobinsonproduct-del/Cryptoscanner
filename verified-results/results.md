# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T00:51:19.553197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50420286520
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f93206baa0865be6625cd334a716816dd9d8fdf3 (atomic ledger/results publication)
**Ledger generation:** 4633 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.186e-06 | 111.749 | 89.854 | +5.73% | +1.38% | 3.68x | 4.8 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 59.06 | 83.167 | 70.776 | +2.37% | -0.52% | 3.66x | 1.7 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.56 | 80.953 | 65.717 | +1.87% | +0.05% | 2.63x | 4.7 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 167.6322 | 79.123 | 66.302 | +2.08% | +0.23% | 2.17x | 6.4 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5982 | 75.253 | 62.335 | +1.29% | -0.42% | 6.93x | 3.3 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77824 | 74.365 | 62.316 | +1.06% | -0.38% | 2.40x | 0.3 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 46062.3 | 73.742 | 60.537 | +0.79% | -0.36% | 4.16x | 0.0 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1538.42 | 68.967 | 65.976 | +1.57% | -1.02% | 1.81x | 0.1 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 54/100 | HIGH 65/100 | Watch | WATCH |
| 9 | XDG/USD | 0.048664 | 66.144 | 52.967 | +1.62% | -0.36% | 3.19x | 3.2 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LINK/USD | 7.96091 | 65.102 | 63.795 | +1.61% | -0.23% | 1.24x | 5.0 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XLM/USD | 0.118747 | 61.300 | 59.133 | +0.60% | -0.50% | 1.46x | 0.1 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ADA/USD | 0.132998 | 60.740 | 58.291 | +1.45% | -0.55% | 1.52x | 4.0 | 2026-12-19T00:51:11.652275+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 89.854 | 4.186e-06 | +1.38% | 3.68x |
| 2 | SOL/USD | 70.776 | 59.06 | -0.52% | 3.66x |
| 3 | TAO/USD | 66.302 | 167.6322 | +0.23% | 2.17x |
| 4 | ETH/USD | 65.976 | 1538.42 | -1.02% | 1.81x |
| 5 | LTC/USD | 65.717 | 42.56 | +0.05% | 2.63x |
| 6 | LINK/USD | 63.795 | 7.96091 | -0.23% | 1.24x |
| 7 | SUI/USD | 62.335 | 0.5982 | -0.42% | 6.93x |
| 8 | XRP/USD | 62.316 | 0.77824 | -0.38% | 2.40x |
| 9 | XBT/USD | 60.537 | 46062.3 | -0.36% | 4.16x |
| 10 | XLM/USD | 59.133 | 0.118747 | -0.50% | 1.46x |
| 11 | ADA/USD | 58.291 | 0.132998 | -0.55% | 1.52x |
| 12 | XDG/USD | 52.967 | 0.048664 | -0.36% | 3.19x |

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

- Persisted scans: 4633; predictions: 45460; observations: 2799805.
- Matured sampled outcomes across 1/6/24/48h: 134998; gap abstentions: 42924. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50420286520 · **Generation:** 4633 · **Legacy run:** 50420286520
**Main quote time:** 2026-12-19T00:51:19.553197+00:00 · **Legacy report time:** 2026-12-19T00:51:43.594436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.186e-06 | 111.75 | +1.38% | 3.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD | 59.06 | 83.17 | -0.52% | 3.66x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 42.56 | 80.95 | +0.05% | 2.63x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 167.6322 | 79.12 | +0.23% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5982 | 75.25 | -0.42% | 6.93x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.77824 | 74.36 | -0.38% | 2.40x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 46062.3 | 73.74 | -0.36% | 4.16x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1538.42 | 68.97 | -1.02% | 1.81x | MODERATE 54/100 | HIGH 65/100 | Watch |
| 9 | XDG/USD | 0.048664 | 66.14 | -0.36% | 3.19x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | LINK/USD | 7.96091 | 65.10 | -0.23% | 1.24x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | XLM/USD | 0.118747 | 61.30 | -0.50% | 1.46x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 12 | ADA/USD | 0.132998 | 60.74 | -0.55% | 1.52x | MODERATE 50/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.198e-06 | 100.00 | +1.38% | 3.68x | 7195 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 167.6322 | 71.04 | +0.23% | 2.17x | 9038 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

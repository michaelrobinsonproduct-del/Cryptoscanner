# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T10:32:41.644183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50475980843
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 426be9b9876d02bbf34ea5a0c15c1137590cea44 (atomic ledger/results publication)
**Ledger generation:** 4672 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0504532 | 98.321 | 83.953 | +5.35% | +0.49% | 2.19x | 1.1 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 4.223e-06 | 96.871 | 96.609 | +6.67% | +0.31% | 0.87x | 2.4 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 179.6665 | 93.982 | 97.237 | +9.40% | +0.01% | 0.67x | 5.5 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6157 | 93.735 | 83.125 | +4.25% | -0.24% | 2.18x | 3.2 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1565.19 | 92.138 | 78.349 | +3.34% | -0.24% | 8.01x | 0.1 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79677 | 91.749 | 78.724 | +3.47% | -0.40% | 4.96x | 1.1 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03975 | 91.507 | 96.640 | +10.79% | -0.05% | 0.51x | 2.5 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 46998.4 | 89.029 | 74.876 | +2.84% | -0.17% | 2.69x | 0.0 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 43.61 | 87.644 | 84.514 | +4.38% | -0.55% | 1.59x | 2.3 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4124 | 80.719 | 71.331 | +2.48% | -0.89% | 2.38x | 2.1 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 59.96 | 80.094 | 81.710 | +3.93% | -0.30% | 0.99x | 1.7 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2591 | 76.501 | 81.578 | +10.44% | -0.04% | 0.51x | 7.7 | 2026-12-19T10:32:33.794328+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.237 | 179.6665 | +0.01% | 0.67x |
| 2 | NIGHT/USD | 96.640 | 0.03975 | -0.05% | 0.51x |
| 3 | PEPE/USD | 96.609 | 4.223e-06 | +0.31% | 0.87x |
| 4 | LTC/USD | 84.514 | 43.61 | -0.55% | 1.59x |
| 5 | XDG/USD | 83.953 | 0.0504532 | +0.49% | 2.19x |
| 6 | SUI/USD | 83.125 | 0.6157 | -0.24% | 2.18x |
| 7 | SOL/USD | 81.710 | 59.96 | -0.30% | 0.99x |
| 8 | WLD/USD | 81.578 | 0.2591 | -0.04% | 0.51x |
| 9 | XRP/USD | 78.724 | 0.79677 | -0.40% | 4.96x |
| 10 | ETH/USD | 78.349 | 1565.19 | -0.24% | 8.01x |
| 11 | XBT/USD | 74.876 | 46998.4 | -0.17% | 2.69x |
| 12 | NEAR/USD | 71.331 | 2.4124 | -0.89% | 2.38x |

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

- Persisted scans: 4672; predictions: 45928; observations: 2823283.
- Matured sampled outcomes across 1/6/24/48h: 135826; gap abstentions: 44023. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50475980843 · **Generation:** 4672 · **Legacy run:** 50475980843
**Main quote time:** 2026-12-19T10:32:41.644183+00:00 · **Legacy report time:** 2026-12-19T10:33:18.717603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0504532 | 98.32 | +0.49% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 4.223e-06 | 96.87 | +0.31% | 0.87x | STRONG 78/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 179.6665 | 93.98 | +0.01% | 0.67x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | SUI/USD | 0.6157 | 93.74 | -0.24% | 2.18x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1565.19 | 92.14 | -0.24% | 8.01x | STRONG 76/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.79677 | 91.75 | -0.40% | 4.96x | STRONG 76/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.03975 | 91.51 | -0.05% | 0.51x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 46998.4 | 89.03 | -0.17% | 2.69x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 43.61 | 87.64 | -0.55% | 1.59x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | NEAR/USD | 2.4124 | 80.72 | -0.89% | 2.38x | STRONG 70/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 59.96 | 80.09 | -0.30% | 0.99x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 12 | WLD/USD | 0.2591 | 76.50 | -0.04% | 0.51x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0503594 | 99.54 | +0.49% | 2.19x | 8353 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 8.0232 | 75.75 | +0.08% | 1.22x | 8118 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

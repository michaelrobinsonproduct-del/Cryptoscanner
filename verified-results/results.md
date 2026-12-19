# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T03:12:03.149258+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50435387340
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f25aa804c96d712939403fa33c8b5202df5ef981 (atomic ledger/results publication)
**Ledger generation:** 4642 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.19e-06 | 89.109 | 87.602 | +5.83% | -0.45% | 1.38x | 4.8 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 8.01033 | 85.308 | 68.731 | +2.24% | +0.32% | 2.72x | 3.9 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03792 | 84.154 | 86.813 | +5.69% | -0.26% | 0.87x | 2.6 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.0992 | 80.325 | 74.229 | +7.69% | +0.75% | 1.23x | 17.2 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1559.08 | 79.365 | 75.525 | +2.94% | +0.38% | 1.19x | 0.1 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.4264 | 77.305 | 73.849 | +3.08% | -0.44% | 1.57x | 5.4 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 46764.6 | 76.357 | 71.294 | +2.33% | +0.09% | 1.46x | 0.0 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TAO/USD | 169.7914 | 76.228 | 75.489 | +3.39% | +0.44% | 0.85x | 6.5 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12046 | 65.721 | 68.088 | +2.05% | -0.26% | 0.89x | 2.5 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6044 | 65.197 | 70.529 | +2.34% | -0.03% | 0.48x | 1.7 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | VVV/USD | 28.28 | 65.192 | 53.616 | +0.33% | +0.43% | 1.94x | 7.4 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 59.33 | 65.153 | 74.057 | +2.84% | +0.05% | 0.08x | 1.7 | 2026-12-19T03:11:56.964282+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 87.602 | 4.19e-06 | -0.45% | 1.38x |
| 2 | NIGHT/USD | 86.813 | 0.03792 | -0.26% | 0.87x |
| 3 | ETH/USD | 75.525 | 1559.08 | +0.38% | 1.19x |
| 4 | TAO/USD | 75.489 | 169.7914 | +0.44% | 0.85x |
| 5 | USELESS/USD | 74.229 | 0.0992 | +0.75% | 1.23x |
| 6 | SOL/USD | 74.057 | 59.33 | +0.05% | 0.08x |
| 7 | NEAR/USD | 73.849 | 2.4264 | -0.44% | 1.57x |
| 8 | XBT/USD | 71.294 | 46764.6 | +0.09% | 1.46x |
| 9 | SUI/USD | 70.529 | 0.6044 | -0.03% | 0.48x |
| 10 | LINK/USD | 68.731 | 8.01033 | +0.32% | 2.72x |
| 11 | XLM/USD | 68.088 | 0.12046 | -0.26% | 0.89x |
| 12 | VVV/USD | 53.616 | 28.28 | +0.43% | 1.94x |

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

- Persisted scans: 4642; predictions: 45568; observations: 2805223.
- Matured sampled outcomes across 1/6/24/48h: 135118; gap abstentions: 43282. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50435387340 · **Generation:** 4642 · **Legacy run:** 50435387340
**Main quote time:** 2026-12-19T03:12:03.149258+00:00 · **Legacy report time:** 2026-12-19T03:12:32.684530+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 4.19e-06 | 89.11 | -0.45% | 1.38x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 8.01033 | 85.31 | +0.32% | 2.72x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03792 | 84.15 | -0.26% | 0.87x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.0992 | 80.32 | +0.75% | 1.23x | STRONG 80/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD ⭐ | 1559.08 | 79.37 | +0.38% | 1.19x | STRONG 85/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD | 2.4264 | 77.30 | -0.44% | 1.57x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD ⭐ | 46764.6 | 76.36 | +0.09% | 1.46x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 169.7914 | 76.23 | +0.44% | 0.85x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.12046 | 65.72 | -0.26% | 0.89x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.6044 | 65.20 | -0.03% | 0.48x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | VVV/USD | 28.28 | 65.19 | +0.43% | 1.94x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 59.33 | 65.15 | +0.05% | 0.08x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1557.42 | 86.30 | +0.38% | 1.19x | 56993 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 46756.1 | 81.80 | +0.09% | 1.46x | 179469 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.0461 | 81.50 | +1.44% | 1.82x | 4007 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.0987 | 77.86 | +0.75% | 1.23x | 2942 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** USELESS/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

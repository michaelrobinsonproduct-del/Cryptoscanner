# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T21:42:11.848408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50393090137
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 97abecee68663a6a23ab42d584e9ea37fc1bd7a0 (atomic ledger/results publication)
**Ledger generation:** 4620 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 28.327 | 112.092 | 95.411 | +8.59% | +0.34% | 6.86x | 9.2 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.3292 | 99.573 | 83.841 | +4.46% | +0.15% | 3.15x | 4.7 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00882 | 87.430 | 89.201 | +10.66% | +0.34% | 0.65x | 11.3 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 4.294 | 82.242 | 80.766 | +8.06% | +0.74% | 0.78x | 8.4 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1498.47 | 81.233 | 85.709 | +4.39% | +0.25% | 0.43x | 0.1 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.59 | 80.760 | 88.728 | +4.93% | +0.03% | 0.19x | 1.5 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5832 | 77.682 | 84.899 | +4.52% | -0.14% | 0.35x | 3.4 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LINK/USD | 7.7277 | 74.948 | 80.514 | +3.74% | +0.33% | 0.28x | 0.0 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 41.81 | 74.162 | 67.284 | +1.93% | +0.10% | 1.64x | 2.4 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | FIL/USD | 0.4607 | 71.724 | 71.187 | +6.87% | +1.30% | 0.40x | 13.0 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0474999 | 69.010 | 73.572 | +4.11% | +0.05% | 0.52x | 0.1 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 57.33 | 65.872 | 70.369 | +2.32% | +0.17% | 0.46x | 1.7 | 2026-12-18T21:42:05.858675+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.411 | 28.327 | +0.34% | 6.86x |
| 2 | MON/USD | 89.201 | 0.00882 | +0.34% | 0.65x |
| 3 | HYPE/USD | 88.728 | 65.59 | +0.03% | 0.19x |
| 4 | ETH/USD | 85.709 | 1498.47 | +0.25% | 0.43x |
| 5 | SUI/USD | 84.899 | 0.5832 | -0.14% | 0.35x |
| 6 | NEAR/USD | 83.841 | 2.3292 | +0.15% | 3.15x |
| 7 | UNI/USD | 80.766 | 4.294 | +0.74% | 0.78x |
| 8 | LINK/USD | 80.514 | 7.7277 | +0.33% | 0.28x |
| 9 | XDG/USD | 73.572 | 0.0474999 | +0.05% | 0.52x |
| 10 | FIL/USD | 71.187 | 0.4607 | +1.30% | 0.40x |
| 11 | SOL/USD | 70.369 | 57.33 | +0.17% | 0.46x |
| 12 | LTC/USD | 67.284 | 41.81 | +0.10% | 1.64x |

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

- Persisted scans: 4620; predictions: 45304; observations: 2791979.
- Matured sampled outcomes across 1/6/24/48h: 134866; gap abstentions: 42455. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50393090137 · **Generation:** 4620 · **Legacy run:** 50393090137
**Main quote time:** 2026-12-18T21:42:11.848408+00:00 · **Legacy report time:** 2026-12-18T21:42:38.814221+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 28.327 | 112.09 | +0.34% | 6.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.3292 | 99.57 | +0.15% | 3.15x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | MON/USD | 0.00882 | 87.43 | +0.34% | 0.65x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD | 4.294 | 82.24 | +0.74% | 0.78x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1498.47 | 81.23 | +0.25% | 0.43x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 65.59 | 80.76 | +0.03% | 0.19x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.5832 | 77.68 | -0.14% | 0.35x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | LINK/USD | 7.7277 | 74.95 | +0.33% | 0.28x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 41.81 | 74.16 | +0.10% | 1.64x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | FIL/USD | 0.4607 | 71.72 | +1.30% | 0.40x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 11 | XDG/USD | 0.0474999 | 69.01 | +0.05% | 0.52x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 57.33 | 65.87 | +0.17% | 0.46x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3294 | 99.85 | +0.15% | 3.15x | 13996 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 28.327 | 94.01 | +0.34% | 6.86x | 10814 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.04427 | 76.42 | +0.93% | 1.11x | 3561 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

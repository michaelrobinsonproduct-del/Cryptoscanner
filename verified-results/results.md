# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T09:11:51.492587+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52085433351
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 852b24c0859498f12094d3cad152151f7a244d91 (atomic ledger/results publication)
**Ledger generation:** 5558 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.7217 | 64.987 | 64.052 | +3.91% | +0.64% | 0.77x | 7.6 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SOL/USD | 60.39 | 62.063 | 59.663 | +0.78% | -0.03% | 1.26x | 1.7 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 813.43 | 59.877 | 61.681 | +1.22% | -0.21% | 0.93x | 3.7 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03897 | 58.307 | 50.092 | +1.64% | +0.44% | 1.60x | 2.6 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.2477 | 57.141 | 47.386 | +3.12% | +2.01% | 0.97x | 13.6 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ETH/USD | 1596.25 | 56.397 | 62.572 | +1.15% | -0.10% | 0.43x | 0.9 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | LINK/USD | 7.87538 | 55.876 | 41.697 | +0.76% | -0.16% | 3.65x | 1.1 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 49689.4 | 55.140 | 60.546 | +0.79% | -0.08% | 0.50x | 0.0 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.1082 | 49.165 | 50.558 | +1.92% | +0.61% | 0.55x | 7.4 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.108591 | 43.062 | 36.223 | +0.35% | +0.05% | 1.66x | 0.1 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XLM/USD | 0.116232 | 42.066 | 45.108 | +0.64% | -0.02% | 0.71x | 0.1 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.286568 | 39.444 | 34.569 | +0.30% | +0.06% | 1.46x | 1.5 | 2026-12-27T09:11:42.412010+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 64.052 | 4.7217 | +0.64% | 0.77x |
| 2 | ETH/USD | 62.572 | 1596.25 | -0.10% | 0.43x |
| 3 | ZEC/USD | 61.681 | 813.43 | -0.21% | 0.93x |
| 4 | XBT/USD | 60.546 | 49689.4 | -0.08% | 0.50x |
| 5 | SOL/USD | 59.663 | 60.39 | -0.03% | 1.26x |
| 6 | ALGO/USD | 50.558 | 0.1082 | +0.61% | 0.55x |
| 7 | NIGHT/USD | 50.092 | 0.03897 | +0.44% | 1.60x |
| 8 | RIVER/USD | 47.386 | 1.2477 | +2.01% | 0.97x |
| 9 | XLM/USD | 45.108 | 0.116232 | -0.02% | 0.71x |
| 10 | LINK/USD | 41.697 | 7.87538 | -0.16% | 3.65x |
| 11 | CAP/USD | 36.223 | 0.108591 | +0.05% | 1.66x |
| 12 | TRX/USD | 34.569 | 0.286568 | +0.06% | 1.46x |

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

- Persisted scans: 5558; predictions: 53572; observations: 3356327.
- Matured sampled outcomes across 1/6/24/48h: 162387; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52085433351 · **Generation:** 5558 · **Legacy run:** 52085433351
**Main quote time:** 2026-12-27T09:11:51.492587+00:00 · **Legacy report time:** 2026-12-27T09:12:24.255470+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.7217 | 64.99 | +0.64% | 0.77x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD | 60.39 | 62.06 | -0.03% | 1.26x | WEAK 41/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 813.43 | 59.88 | -0.21% | 0.93x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03897 | 58.31 | +0.44% | 1.60x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 5 | RIVER/USD | 1.2477 | 57.14 | +2.01% | 0.97x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 6 | ETH/USD | 1596.25 | 56.40 | -0.10% | 0.43x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | LINK/USD | 7.87538 | 55.88 | -0.16% | 3.65x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 49689.4 | 55.14 | -0.08% | 0.50x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ALGO/USD | 0.1082 | 49.16 | +0.61% | 0.55x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.108591 | 43.06 | +0.05% | 1.66x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 11 | XLM/USD | 0.116232 | 42.07 | -0.02% | 0.71x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.286568 | 39.44 | +0.06% | 1.46x | MODERATE 55/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03897 | 61.23 | +0.44% | 1.60x | 25594 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

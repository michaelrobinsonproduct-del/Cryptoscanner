# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T00:15:43.863301+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49938587181
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 59146743f0878f9e528985d64d30cb37a706bf2e (atomic ledger/results publication)
**Ledger generation:** 4437 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.03 | 112.823 | 80.643 | +7.72% | +6.56% | 1.72x | 13.4 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | VVV/USD | 24.854 | 64.649 | 47.181 | +0.53% | +0.49% | 2.98x | 10.1 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.72 | 61.364 | 56.199 | +0.28% | +0.22% | 1.41x | 1.6 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AAVE/USD | 86.6 | 55.943 | 38.566 | +0.35% | +0.48% | 23.24x | 5.8 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 655.67 | 55.533 | 55.965 | +0.61% | +0.73% | 0.59x | 6.6 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03285 | 54.685 | 49.456 | +1.05% | +0.68% | 1.18x | 3.0 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1433 | 46.388 | 28.927 | +0.63% | +0.49% | 2.90x | 13.9 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | STRK/USD | 0.03901 | 40.710 | 34.635 | +0.28% | +0.18% | 1.52x | 15.4 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.06327 | 33.390 | 38.595 | +0.67% | +0.59% | 0.19x | 11.1 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SENT/USD | 0.027238 | 32.970 | 32.279 | +0.99% | +1.66% | 0.24x | 12.5 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | WEAK 41/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0813 | 28.074 | 23.489 | +0.49% | +0.62% | 1.15x | 24.6 | 2026-12-17T00:15:35.765353+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 80.643 | 0.03 | +6.56% | 1.72x |
| 2 | HYPE/USD | 56.199 | 63.72 | +0.22% | 1.41x |
| 3 | ZEC/USD | 55.965 | 655.67 | +0.73% | 0.59x |
| 4 | NIGHT/USD | 49.456 | 0.03285 | +0.68% | 1.18x |
| 5 | VVV/USD | 47.181 | 24.854 | +0.49% | 2.98x |
| 6 | FARTCOIN/USD | 38.595 | 0.06327 | +0.59% | 0.19x |
| 7 | AAVE/USD | 38.566 | 86.6 | +0.48% | 23.24x |
| 8 | STRK/USD | 34.635 | 0.03901 | +0.18% | 1.52x |
| 9 | SENT/USD | 32.279 | 0.027238 | +1.66% | 0.24x |
| 10 | PONS/USD | 28.927 | 0.1433 | +0.49% | 2.90x |
| 11 | FET/USD | 23.489 | 0.0813 | +0.62% | 1.15x |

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

- Persisted scans: 4437; predictions: 43117; observations: 2682290.
- Matured sampled outcomes across 1/6/24/48h: 126994; gap abstentions: 40479. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49938587181 · **Generation:** 4437 · **Legacy run:** 49938587181
**Main quote time:** 2026-12-17T00:15:43.863301+00:00 · **Legacy report time:** 2026-12-17T00:16:20.492000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.03 | 112.82 | +6.56% | 1.72x | STRONG 90/100 | VERY_HIGH 71/100 | Watch |
| 2 | VVV/USD ⭐ | 24.854 | 64.65 | +0.49% | 2.98x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 63.72 | 61.36 | +0.22% | 1.41x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD ⭐ | 86.6 | 55.94 | +0.48% | 23.24x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD | 655.67 | 55.53 | +0.73% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03285 | 54.68 | +0.68% | 1.18x | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | PONS/USD ⭐ | 0.1433 | 46.39 | +0.49% | 2.90x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 8 | STRK/USD | 0.03901 | 40.71 | +0.18% | 1.52x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | FARTCOIN/USD | 0.06327 | 33.39 | +0.59% | 0.19x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | SENT/USD | 0.027238 | 32.97 | +1.66% | 0.24x | WEAK 41/100 | EXTREME 88/100 | Do nothing |
| 11 | FET/USD | 0.0813 | 28.07 | +0.62% | 1.15x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.62 | 52.65 | +0.22% | 1.41x | 14913 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 24.854 | 48.82 | +0.49% | 2.98x | 10869 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03283 | 44.77 | +0.68% | 1.18x | 18621 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | AAVE/USD ⭐ | 86.6 | 42.14 | +0.48% | 23.24x | 4299 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | PONS/USD ⭐ | 0.1433 | 39.53 | +0.49% | 2.90x | 4982 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, HYPE/USD, AAVE/USD, NIGHT/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

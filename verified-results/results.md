# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T19:58:19.514467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49632963005
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b14279bab8033719badab4f6c143b4bebc03008 (atomic ledger/results publication)
**Ledger generation:** 4288 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.954 | 100.841 | 89.643 | +6.66% | -0.76% | 2.61x | 9.6 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10088 | 91.985 | 95.534 | +10.86% | +0.28% | 0.51x | 8.9 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LINK/USD | 7.12138 | 88.385 | 76.172 | +3.36% | -0.56% | 3.95x | 4.7 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.29 | 88.165 | 92.945 | +5.53% | -0.85% | 0.95x | 1.6 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3587 | 83.555 | 72.335 | +2.75% | -0.38% | 2.31x | 3.8 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CRV/USD | 0.1234 | 82.123 | 71.581 | +5.84% | -0.89% | 5.20x | 11.3 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | LTC/USD | 40.01 | 76.570 | 60.819 | +1.01% | +0.15% | 10.51x | 2.5 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | QNT/USD | 115.21 | 75.875 | 70.794 | +3.62% | -0.04% | 1.53x | 5.2 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.05906 | 72.881 | 74.358 | +8.35% | -0.72% | 1.21x | 18.6 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ADA/USD | 0.121271 | 72.389 | 65.302 | +3.03% | -0.32% | 1.87x | 5.4 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | STRK/USD | 0.04469 | 68.450 | 78.219 | +5.58% | -0.45% | 0.25x | 11.2 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1405.61 | 59.412 | 66.120 | +1.59% | -0.22% | 0.44x | 0.1 | 2026-12-15T19:58:09.848548+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.534 | 0.10088 | +0.28% | 0.51x |
| 2 | HYPE/USD | 92.945 | 64.29 | -0.85% | 0.95x |
| 3 | VVV/USD | 89.643 | 22.954 | -0.76% | 2.61x |
| 4 | STRK/USD | 78.219 | 0.04469 | -0.45% | 0.25x |
| 5 | LINK/USD | 76.172 | 7.12138 | -0.56% | 3.95x |
| 6 | FARTCOIN/USD | 74.358 | 0.05906 | -0.72% | 1.21x |
| 7 | NEAR/USD | 72.335 | 2.3587 | -0.38% | 2.31x |
| 8 | CRV/USD | 71.581 | 0.1234 | -0.89% | 5.20x |
| 9 | QNT/USD | 70.794 | 115.21 | -0.04% | 1.53x |
| 10 | ETH/USD | 66.120 | 1405.61 | -0.22% | 0.44x |
| 11 | ADA/USD | 65.302 | 0.121271 | -0.32% | 1.87x |
| 12 | LTC/USD | 60.819 | 40.01 | +0.15% | 10.51x |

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

- Persisted scans: 4288; predictions: 41368; observations: 2593093.
- Matured sampled outcomes across 1/6/24/48h: 122381; gap abstentions: 38272. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49632963005 · **Generation:** 4288 · **Legacy run:** 49632963005
**Main quote time:** 2026-12-15T19:58:19.514467+00:00 · **Legacy report time:** 2026-12-15T19:58:43.101400+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.954 | 100.84 | -0.76% | 2.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.10088 | 91.98 | +0.28% | 0.51x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | LINK/USD | 7.12138 | 88.39 | -0.56% | 3.95x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 64.29 | 88.16 | -0.85% | 0.95x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | NEAR/USD | 2.3587 | 83.56 | -0.38% | 2.31x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | CRV/USD | 0.1234 | 82.12 | -0.89% | 5.20x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 7 | LTC/USD | 40.01 | 76.57 | +0.15% | 10.51x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | QNT/USD | 115.21 | 75.88 | -0.04% | 1.53x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | FARTCOIN/USD | 0.05906 | 72.88 | -0.72% | 1.21x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 10 | ADA/USD | 0.121271 | 72.39 | -0.32% | 1.87x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | STRK/USD | 0.04469 | 68.45 | -0.45% | 0.25x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | ETH/USD | 1405.61 | 59.41 | -0.22% | 0.44x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

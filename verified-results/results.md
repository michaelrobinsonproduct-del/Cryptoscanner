# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T22:50:18.983743+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52855586765
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2bd8ef3c69d07af1afc30442099139749961b10a (atomic ledger/results publication)
**Ledger generation:** 5990 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04285 | 102.212 | 85.324 | +5.00% | +0.89% | 2.24x | 9.3 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.9079 | 87.626 | 92.992 | +8.75% | +0.15% | 0.39x | 8.0 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CC/USD | 0.0961 | 87.590 | 96.358 | +7.28% | -1.24% | 0.74x | 7.3 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | PENGU/USD | 0.003532 | 86.572 | 89.488 | +7.78% | +0.11% | 0.65x | 2.8 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 49651 | 74.289 | 78.720 | +3.39% | +0.18% | 0.46x | 0.0 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 2.418 | 72.501 | 81.740 | +9.96% | -1.23% | 0.69x | 12.4 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1582.69 | 70.455 | 75.399 | +3.03% | -0.09% | 0.55x | 1.6 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AAVE/USD | 95.01 | 69.172 | 73.702 | +4.89% | +0.11% | 0.49x | 8.4 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1262 | 67.763 | 78.014 | +8.05% | -1.25% | 0.60x | 15.9 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.11661 | 65.132 | 72.866 | +2.61% | +0.09% | 0.18x | 0.9 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.54869 | 62.892 | 68.070 | +1.97% | +0.06% | 0.45x | 1.5 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HYPE/USD | 65.71 | 57.878 | 64.288 | +1.44% | -0.20% | 0.46x | 1.5 | 2026-12-30T22:50:12.495621+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.358 | 0.0961 | -1.24% | 0.74x |
| 2 | UNI/USD | 92.992 | 4.9079 | +0.15% | 0.39x |
| 3 | PENGU/USD | 89.488 | 0.003532 | +0.11% | 0.65x |
| 4 | NIGHT/USD | 85.324 | 0.04285 | +0.89% | 2.24x |
| 5 | LIGHTER/USD | 81.740 | 2.418 | -1.23% | 0.69x |
| 6 | XBT/USD | 78.720 | 49651 | +0.18% | 0.46x |
| 7 | ENA/USD | 78.014 | 0.1262 | -1.25% | 0.60x |
| 8 | ETH/USD | 75.399 | 1582.69 | -0.09% | 0.55x |
| 9 | AAVE/USD | 73.702 | 95.01 | +0.11% | 0.49x |
| 10 | ALGO/USD | 72.866 | 0.11661 | +0.09% | 0.18x |
| 11 | LINK/USD | 68.070 | 7.54869 | +0.06% | 0.45x |
| 12 | HYPE/USD | 64.288 | 65.71 | -0.20% | 0.46x |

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

- Persisted scans: 5990; predictions: 57906; observations: 3617474.
- Matured sampled outcomes across 1/6/24/48h: 177074; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52855586765 · **Generation:** 5990 · **Legacy run:** 52855586765
**Main quote time:** 2026-12-30T22:50:18.983743+00:00 · **Legacy report time:** 2026-12-30T22:50:59.570111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04285 | 102.21 | +0.89% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.9079 | 87.63 | +0.15% | 0.39x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | CC/USD | 0.0961 | 87.59 | -1.24% | 0.74x | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | PENGU/USD | 0.003532 | 86.57 | +0.11% | 0.65x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 49651 | 74.29 | +0.18% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | LIGHTER/USD | 2.418 | 72.50 | -1.23% | 0.69x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 7 | ETH/USD | 1582.69 | 70.45 | -0.09% | 0.55x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | AAVE/USD | 95.01 | 69.17 | +0.11% | 0.49x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.1262 | 67.76 | -1.25% | 0.60x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 10 | ALGO/USD | 0.11661 | 65.13 | +0.09% | 0.18x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.54869 | 62.89 | +0.06% | 0.45x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | HYPE/USD | 65.71 | 57.88 | -0.20% | 0.46x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04278 | 100.00 | +0.89% | 2.24x | 29283 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.899e-06 | 84.57 | +0.36% | 2.05x | 2810 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

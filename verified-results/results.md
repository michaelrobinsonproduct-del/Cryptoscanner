# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T04:29:30.166186+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52678653673
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f68029b6268e96a3a438f0fd74029834b8329a5 (atomic ledger/results publication)
**Ledger generation:** 5895 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06187 | 95.716 | 81.359 | +5.44% | +0.18% | 2.35x | 6.5 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.468 | 83.591 | 67.140 | +2.28% | +0.29% | 2.75x | 7.7 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003417 | 75.504 | 70.069 | +4.27% | +0.79% | 1.15x | 8.8 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.09325 | 72.921 | 79.895 | +4.10% | -0.64% | 0.62x | 2.1 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.07 | 69.962 | 57.365 | +0.45% | +0.40% | 2.06x | 1.5 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04194 | 68.579 | 59.702 | +2.77% | +0.00% | 1.89x | 9.6 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.5369 | 65.012 | 46.718 | +0.53% | +0.66% | 6.96x | 5.7 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1541.25 | 64.884 | 57.273 | +0.33% | +0.61% | 1.46x | 0.1 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ZEC/USD | 873.83 | 64.831 | 60.560 | +1.04% | +0.98% | 0.94x | 3.4 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BASED/USD | 0.06256 | 46.243 | 51.710 | +3.87% | +0.10% | 0.41x | 15.9 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | AVNT/USD | 0.04931 | 40.862 | 54.577 | +9.55% | -1.87% | 0.56x | 42.5 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | ENSO/USD | 0.3209 | 38.521 | 36.716 | +1.74% | +0.31% | 1.02x | 12.5 | 2026-12-30T04:29:23.401607+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 81.359 | 0.06187 | +0.18% | 2.35x |
| 2 | CC/USD | 79.895 | 0.09325 | -0.64% | 0.62x |
| 3 | PENGU/USD | 70.069 | 0.003417 | +0.79% | 1.15x |
| 4 | VVV/USD | 67.140 | 36.468 | +0.29% | 2.75x |
| 5 | ZEC/USD | 60.560 | 873.83 | +0.98% | 0.94x |
| 6 | NIGHT/USD | 59.702 | 0.04194 | +0.00% | 1.89x |
| 7 | HYPE/USD | 57.365 | 65.07 | +0.40% | 2.06x |
| 8 | ETH/USD | 57.273 | 1541.25 | +0.61% | 1.46x |
| 9 | AVNT/USD | 54.577 | 0.04931 | -1.87% | 0.56x |
| 10 | BASED/USD | 51.710 | 0.06256 | +0.10% | 0.41x |
| 11 | UNI/USD | 46.718 | 4.5369 | +0.66% | 6.96x |
| 12 | ENSO/USD | 36.716 | 0.3209 | +0.31% | 1.02x |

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

- Persisted scans: 5895; predictions: 56770; observations: 3560053.
- Matured sampled outcomes across 1/6/24/48h: 172983; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1161 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52678653673 · **Generation:** 5895 · **Legacy run:** 52678653673
**Main quote time:** 2026-12-30T04:29:30.166186+00:00 · **Legacy report time:** 2026-12-30T04:30:16.256556+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06187 | 95.72 | +0.18% | 2.35x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 36.468 | 83.59 | +0.29% | 2.75x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD ⭐ | 0.003417 | 75.50 | +0.79% | 1.15x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.09325 | 72.92 | -0.64% | 0.62x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD ⭐ | 65.07 | 69.96 | +0.40% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD ⭐ | 0.04194 | 68.58 | +0.00% | 1.89x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD ⭐ | 4.5369 | 65.01 | +0.66% | 6.96x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1541.25 | 64.88 | +0.61% | 1.46x | STRONG 87/100 | HIGH 55/100 | Watch |
| 9 | ZEC/USD | 873.83 | 64.83 | +0.98% | 0.94x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | BASED/USD | 0.06256 | 46.24 | +0.10% | 0.41x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 11 | AVNT/USD | 0.04931 | 40.86 | -1.87% | 0.56x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 12 | ENSO/USD | 0.3209 | 38.52 | +0.31% | 1.02x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.00342 | 83.61 | +0.12% | 1.31x | 9196 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04199 | 69.91 | +0.17% | 1.91x | 24174 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 64.98 | 57.68 | +0.18% | 2.12x | 19386 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1539.35 | 57.24 | +0.17% | 1.60x | 37181 | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD ⭐ | 4.5369 | 48.22 | +0.49% | 4.89x | 5059 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PENGU/USD, HYPE/USD, NIGHT/USD, UNI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

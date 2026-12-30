# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T20:47:20.994888+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52835599840
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 24ddf4561482640074a45e96b6da607c71355b58 (atomic ledger/results publication)
**Ledger generation:** 5981 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5249 | 96.963 | 96.628 | +10.77% | +1.16% | 0.45x | 6.7 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | UNI/USD | 4.7603 | 90.567 | 92.081 | +5.48% | +0.39% | 0.65x | 2.5 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 950.59 | 89.693 | 98.211 | +9.92% | -0.47% | 0.39x | 3.6 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.11709 | 88.043 | 72.402 | +3.04% | +0.13% | 3.95x | 7.7 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.377 | 81.693 | 83.095 | +8.09% | -0.33% | 1.03x | 8.4 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 6 | CC/USD | 0.09332 | 80.823 | 83.689 | +4.17% | +0.30% | 0.56x | 1.1 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04216 | 79.363 | 72.222 | +3.31% | +0.48% | 1.48x | 11.9 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1557.95 | 70.936 | 64.883 | +1.42% | -0.08% | 1.65x | 0.1 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 48228.5 | 53.317 | 57.985 | +0.43% | -0.11% | 0.59x | 0.0 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.4228 | 44.301 | 43.694 | +1.58% | -0.36% | 1.24x | 5.6 | 2026-12-30T20:47:12.542572+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.211 | 950.59 | -0.47% | 0.39x |
| 2 | NEAR/USD | 96.628 | 2.5249 | +1.16% | 0.45x |
| 3 | UNI/USD | 92.081 | 4.7603 | +0.39% | 0.65x |
| 4 | CC/USD | 83.689 | 0.09332 | +0.30% | 0.56x |
| 5 | LIGHTER/USD | 83.095 | 2.377 | -0.33% | 1.03x |
| 6 | ALGO/USD | 72.402 | 0.11709 | +0.13% | 3.95x |
| 7 | NIGHT/USD | 72.222 | 0.04216 | +0.48% | 1.48x |
| 8 | ETH/USD | 64.883 | 1557.95 | -0.08% | 1.65x |
| 9 | XBT/USD | 57.985 | 48228.5 | -0.11% | 0.59x |
| 10 | PEARL/USD | 43.694 | 1.4228 | -0.36% | 1.24x |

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

- Persisted scans: 5981; predictions: 57798; observations: 3612025.
- Matured sampled outcomes across 1/6/24/48h: 176573; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1178 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52835599840 · **Generation:** 5981 · **Legacy run:** 52835599840
**Main quote time:** 2026-12-30T20:47:20.994888+00:00 · **Legacy report time:** 2026-12-30T20:47:59.688017+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5249 | 96.96 | +1.16% | 0.45x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | UNI/USD | 4.7603 | 90.57 | +0.39% | 0.65x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 950.59 | 89.69 | -0.47% | 0.39x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.11709 | 88.04 | +0.13% | 3.95x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | LIGHTER/USD | 2.377 | 81.69 | -0.33% | 1.03x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 6 | CC/USD | 0.09332 | 80.82 | +0.30% | 0.56x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04216 | 79.36 | +0.48% | 1.48x | STRONG 90/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1557.95 | 70.94 | -0.08% | 1.65x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 48228.5 | 53.32 | -0.11% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEARL/USD | 1.4228 | 44.30 | -0.36% | 1.24x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11709 | 81.82 | +0.13% | 3.95x | 12650 | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.1215 | 81.70 | +0.25% | 2.39x | 4217 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.0421 | 79.01 | +0.48% | 1.48x | 30495 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

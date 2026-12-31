# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T14:14:38.697017+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52978301475
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8cd5774e364c807938be9fafc3b1a8c754c38821 (atomic ledger/results publication)
**Ledger generation:** 6057 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1066.6 | 113.751 | 96.997 | +9.58% | +0.56% | 2.40x | 6.0 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10291 | 108.926 | 93.187 | +5.73% | +1.33% | 1.91x | 3.9 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 71.2 | 99.750 | 98.594 | +7.60% | +0.35% | 0.94x | 2.8 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LTC/USD | 41.58 | 92.345 | 77.345 | +3.54% | +0.00% | 3.16x | 4.8 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 62.66 | 86.957 | 80.996 | +3.83% | +0.40% | 1.40x | 1.6 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.00371 | 84.869 | 93.235 | +6.55% | -0.78% | 0.55x | 2.7 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DASH/USD | 36.012 | 83.148 | 81.465 | +5.25% | -0.24% | 1.29x | 10.3 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XDG/USD | 0.047924 | 81.965 | 67.995 | +1.90% | +0.19% | 2.30x | 0.0 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1643.32 | 77.641 | 76.375 | +3.06% | +0.44% | 0.91x | 0.1 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.74823 | 77.133 | 64.620 | +1.53% | +0.05% | 2.22x | 2.1 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.6384 | 72.931 | 76.489 | +3.50% | -0.28% | 0.79x | 6.1 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 50945.7 | 71.550 | 68.980 | +2.00% | +0.19% | 1.16x | 0.0 | 2026-12-31T14:14:30.195542+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.594 | 71.2 | +0.35% | 0.94x |
| 2 | ZEC/USD | 96.997 | 1066.6 | +0.56% | 2.40x |
| 3 | PUMP/USD | 93.235 | 0.00371 | -0.78% | 0.55x |
| 4 | CC/USD | 93.187 | 0.10291 | +1.33% | 1.91x |
| 5 | DASH/USD | 81.465 | 36.012 | -0.24% | 1.29x |
| 6 | SOL/USD | 80.996 | 62.66 | +0.40% | 1.40x |
| 7 | LTC/USD | 77.345 | 41.58 | +0.00% | 3.16x |
| 8 | NEAR/USD | 76.489 | 2.6384 | -0.28% | 0.79x |
| 9 | ETH/USD | 76.375 | 1643.32 | +0.44% | 0.91x |
| 10 | XBT/USD | 68.980 | 50945.7 | +0.19% | 1.16x |
| 11 | XDG/USD | 67.995 | 0.047924 | +0.19% | 2.30x |
| 12 | LINK/USD | 64.620 | 7.74823 | +0.05% | 2.22x |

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

- Persisted scans: 6057; predictions: 58704; observations: 3658027.
- Matured sampled outcomes across 1/6/24/48h: 180690; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1263 (sampled only; not a success-rate estimate).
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

**Writer:** 52978301475 · **Generation:** 6057 · **Legacy run:** 52978301475
**Main quote time:** 2026-12-31T14:14:38.697017+00:00 · **Legacy report time:** 2026-12-31T14:15:15.975899+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1066.6 | 113.75 | +0.56% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.10291 | 108.93 | +1.33% | 1.91x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 71.2 | 99.75 | +0.35% | 0.94x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | LTC/USD | 41.58 | 92.34 | +0.00% | 3.16x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 62.66 | 86.96 | +0.40% | 1.40x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.00371 | 84.87 | -0.78% | 0.55x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | DASH/USD | 36.012 | 83.15 | -0.24% | 1.29x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 8 | XDG/USD | 0.047924 | 81.96 | +0.19% | 2.30x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1643.32 | 77.64 | +0.44% | 0.91x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.74823 | 77.13 | +0.05% | 2.22x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.6384 | 72.93 | -0.28% | 0.79x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD ⭐ | 50945.7 | 71.55 | +0.19% | 1.16x | STRONG 71/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1066.84 | 99.31 | +0.45% | 2.46x | 50151 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.62 | 95.86 | +0.10% | 1.41x | 37938 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 50944.7 | 79.57 | +0.12% | 1.82x | 176512 | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | ACU/USD | 0.1133 | 77.17 | +0.44% | 1.63x | 15326 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 5 | QNT/USD | 117.33 | 76.97 | +0.15% | 1.05x | 3845 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, SOL/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

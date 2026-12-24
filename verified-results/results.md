# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T01:15:22.579351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51479737004
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 161c265fcfe5b58df96c5daee6fe957549f2555f (atomic ledger/results publication)
**Ledger generation:** 5217 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47134.8 | 70.331 | 56.928 | +0.28% | +0.29% | 2.19x | 0.0 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEARL/USD | 1.4521 | 45.928 | 43.218 | +1.39% | +0.67% | 0.94x | 5.5 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16231 | 43.196 | 37.310 | +0.45% | +0.48% | 1.35x | 8.6 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AAVE/USD | 92.57 | 32.444 | 38.410 | +0.38% | -0.05% | 0.43x | 4.3 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | GEN/USD | 0.03022 | 29.116 | 30.733 | +1.75% | -1.18% | 1.43x | 33.1 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | USELESS/USD | 0.11705 | 28.334 | 30.194 | +0.83% | +1.05% | 0.29x | 23.1 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | Q/USD | 0.02592 | 18.892 | 14.033 | +0.67% | -1.78% | 2.38x | 44.1 | 2026-12-24T01:15:18.477811+00:00 | Not calibrated | WEAK 24/100 | EXTREME 99/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.928 | 47134.8 | +0.29% | 2.19x |
| 2 | PEARL/USD | 43.218 | 1.4521 | +0.67% | 0.94x |
| 3 | AAVE/USD | 38.410 | 92.57 | -0.05% | 0.43x |
| 4 | ONDO/USD | 37.310 | 0.16231 | +0.48% | 1.35x |
| 5 | GEN/USD | 30.733 | 0.03022 | -1.18% | 1.43x |
| 6 | USELESS/USD | 30.194 | 0.11705 | +1.05% | 0.29x |
| 7 | Q/USD | 14.033 | 0.02592 | -1.78% | 2.38x |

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

- Persisted scans: 5217; predictions: 50385; observations: 3150680.
- Matured sampled outcomes across 1/6/24/48h: 148793; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1075 (sampled only; not a success-rate estimate).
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

**Writer:** 51479737004 · **Generation:** 5217 · **Legacy run:** 51479737004
**Main quote time:** 2026-12-24T01:15:22.579351+00:00 · **Legacy report time:** 2026-12-24T01:16:22.067148+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47134.8 | 70.33 | +0.29% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD | 1.4521 | 45.93 | +0.67% | 0.94x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16231 | 43.20 | +0.48% | 1.35x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | AAVE/USD | 92.57 | 32.44 | -0.05% | 0.43x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | GEN/USD | 0.03022 | 29.12 | -1.18% | 1.43x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | USELESS/USD | 0.11705 | 28.33 | +1.05% | 0.29x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 7 | Q/USD | 0.02592 | 18.89 | -1.78% | 2.38x | WEAK 24/100 | EXTREME 99/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47138.4 | 61.03 | +0.29% | 2.19x | 143697 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1528.37 | 57.50 | +0.30% | 1.43x | 44010 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.72733 | 49.68 | +0.20% | 6.58x | 3739 | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 169.0893 | 46.55 | +0.41% | 1.82x | 9979 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 3.892e-06 | 44.19 | +0.28% | 3.81x | 3719 | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | ONDO/USD ⭐ | 0.16231 | 35.28 | +0.48% | 1.35x | 8135 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

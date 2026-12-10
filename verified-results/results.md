# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T03:19:24.968175+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48462828073
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c1cf797047cb588813f7a182cc5e406d6edf1af3 (atomic ledger/results publication)
**Ledger generation:** 3624 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08206 | 98.672 | 72.775 | +6.71% | +2.18% | 3.09x | 30.6 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.414 | 75.638 | 59.763 | +2.25% | +0.17% | 2.64x | 10.2 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 358.24 | 54.463 | 53.049 | +0.28% | +0.66% | 0.81x | 7.8 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TAO/USD | 150.5488 | 50.055 | 53.518 | +0.28% | +0.23% | 0.54x | 6.9 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.456 | 41.105 | 35.437 | +1.21% | +0.17% | 1.48x | 11.0 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 6 | JUP/USD | 0.20546 | 25.718 | 29.656 | +0.68% | -0.22% | 0.72x | 13.6 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | EUL/USD | 0.7348 | 23.627 | 17.350 | +1.07% | -0.03% | 1.64x | 42.4 | 2026-12-10T03:19:21.079724+00:00 | Not calibrated | WEAK 17/100 | EXTREME 95/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 72.775 | 0.08206 | +2.18% | 3.09x |
| 2 | VVV/USD | 59.763 | 25.414 | +0.17% | 2.64x |
| 3 | TAO/USD | 53.518 | 150.5488 | +0.23% | 0.54x |
| 4 | XMR/USD | 53.049 | 358.24 | +0.66% | 0.81x |
| 5 | PEARL/USD | 35.437 | 1.456 | +0.17% | 1.48x |
| 6 | JUP/USD | 29.656 | 0.20546 | -0.22% | 0.72x |
| 7 | EUL/USD | 17.350 | 0.7348 | -0.03% | 1.64x |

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

- Persisted scans: 3624; predictions: 34065; observations: 2195718.
- Matured sampled outcomes across 1/6/24/48h: 95986; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 635 (sampled only; not a success-rate estimate).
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

**Writer:** 48462828073 · **Generation:** 3624 · **Legacy run:** 48462828073
**Main quote time:** 2026-12-10T03:19:24.968175+00:00 · **Legacy report time:** 2026-12-10T03:20:06.247686+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08206 | 98.67 | +2.18% | 3.09x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.414 | 75.64 | +0.17% | 2.64x | STRONG 88/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD ⭐ | 358.24 | 54.46 | +0.66% | 0.81x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD | 150.5488 | 50.06 | +0.23% | 0.54x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.456 | 41.11 | +0.17% | 1.48x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 6 | JUP/USD | 0.20546 | 25.72 | -0.22% | 0.72x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 7 | EUL/USD ⭐ | 0.7348 | 23.63 | -0.03% | 1.64x | WEAK 27/100 | EXTREME 95/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08137 | 93.77 | +3.80% | 3.37x | 12751 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | VVV/USD ⭐ | 25.5 | 75.85 | +0.99% | 12.75x | 9971 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | DOT/USD | 0.5398 | 52.98 | +0.09% | 3.84x | 10178 | STRONG 71/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 358.58 | 45.80 | +0.43% | 1.75x | 8280 | STRONG 78/100 | HIGH 55/100 | Consider small entry |
| 5 | PEARL/USD ⭐ | 1.4556 | 40.24 | +0.31% | 1.41x | 3630 | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | EUL/USD ⭐ | 0.7348 | 27.25 | +0.66% | 1.30x | 1269 | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRUST/USD, VVV/USD, XMR/USD, PEARL/USD, EUL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

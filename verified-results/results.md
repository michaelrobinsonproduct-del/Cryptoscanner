# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T20:44:04.638734+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48400195654
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 96b471b729933125ae04be53370c36ee4972657e (atomic ledger/results publication)
**Ledger generation:** 3587 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49955.7 | 92.530 | 93.088 | +5.63% | +0.26% | 0.82x | 2.6 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.47 | 89.758 | 90.570 | +5.31% | +0.44% | 0.70x | 3.2 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1492.43 | 86.662 | 85.082 | +4.48% | +0.24% | 1.04x | 2.6 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 61.49 | 74.231 | 73.790 | +3.03% | +0.11% | 0.99x | 4.9 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4239 | 72.713 | 64.595 | +4.76% | -0.07% | 1.85x | 1.4 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80824 | 71.346 | 71.959 | +2.50% | +0.26% | 0.81x | 1.1 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CAP/USD | 0.09282 | 62.960 | 68.233 | +11.32% | -0.72% | 0.83x | 29.4 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | VVV/USD | 23.681 | 62.288 | 62.636 | +2.97% | +0.60% | 0.67x | 7.6 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129337 | 61.674 | 62.024 | +1.42% | +0.48% | 0.72x | 5.9 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AERO/USD | 0.3292 | 60.460 | 62.238 | +5.55% | +1.33% | 0.16x | 21.3 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.38146 | 57.461 | 62.100 | +1.59% | +0.66% | 0.21x | 8.1 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04805 | 56.834 | 44.259 | +1.01% | +0.71% | 1.90x | 4.2 | 2026-12-09T20:43:55.914938+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 93.088 | 49955.7 | +0.26% | 0.82x |
| 2 | HYPE/USD | 90.570 | 62.47 | +0.44% | 0.70x |
| 3 | ETH/USD | 85.082 | 1492.43 | +0.24% | 1.04x |
| 4 | SOL/USD | 73.790 | 61.49 | +0.11% | 0.99x |
| 5 | XRP/USD | 71.959 | 0.80824 | +0.26% | 0.81x |
| 6 | CAP/USD | 68.233 | 0.09282 | -0.72% | 0.83x |
| 7 | PEARL/USD | 64.595 | 1.4239 | -0.07% | 1.85x |
| 8 | VVV/USD | 62.636 | 23.681 | +0.60% | 0.67x |
| 9 | AERO/USD | 62.238 | 0.3292 | +1.33% | 0.16x |
| 10 | LINK/USD | 62.100 | 7.38146 | +0.66% | 0.21x |
| 11 | ADA/USD | 62.024 | 0.129337 | +0.48% | 0.72x |
| 12 | HBAR/USD | 44.259 | 0.04805 | +0.71% | 1.90x |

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

- Persisted scans: 3587; predictions: 33772; observations: 2173592.
- Matured sampled outcomes across 1/6/24/48h: 94783; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48400195654 · **Generation:** 3587 · **Legacy run:** 48400195654
**Main quote time:** 2026-12-09T20:44:04.638734+00:00 · **Legacy report time:** 2026-12-09T20:44:37.125195+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49955.7 | 92.53 | +0.26% | 0.82x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 62.47 | 89.76 | +0.44% | 0.70x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD ⭐ | 1492.43 | 86.66 | +0.24% | 1.04x | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 61.49 | 74.23 | +0.11% | 0.99x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | PEARL/USD | 1.4239 | 72.71 | -0.07% | 1.85x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | XRP/USD | 0.80824 | 71.35 | +0.26% | 0.81x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 7 | CAP/USD | 0.09282 | 62.96 | -0.72% | 0.83x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | VVV/USD | 23.681 | 62.29 | +0.60% | 0.67x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.129337 | 61.67 | +0.48% | 0.72x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | AERO/USD | 0.3292 | 60.46 | +1.33% | 0.16x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 11 | LINK/USD | 7.38146 | 57.46 | +0.66% | 0.21x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04805 | 56.83 | +0.71% | 1.90x | STRONG 73/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1494.83 | 94.45 | +0.24% | 1.04x | 53187 | STRONG 92/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

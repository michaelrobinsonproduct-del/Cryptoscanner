# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:13:53.401077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52560341308
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** efa4ca67f8a0add5134329f4c248763745f6a769 (atomic ledger/results publication)
**Ledger generation:** 5823 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09608 | 99.576 | 91.441 | +8.56% | +0.97% | 1.33x | 2.1 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003455 | 77.053 | 79.511 | +8.96% | +0.06% | 0.73x | 8.7 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 844.25 | 75.558 | 74.172 | +3.33% | -0.28% | 1.28x | 8.3 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05885 | 72.035 | 77.901 | +7.98% | -0.80% | 0.81x | 20.4 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10847 | 60.904 | 55.788 | +1.74% | +0.04% | 1.49x | 7.4 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2282 | 60.106 | 59.062 | +1.00% | -0.17% | 1.19x | 5.8 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CAP/USD | 0.104214 | 57.228 | 56.650 | +4.44% | +0.80% | 0.66x | 15.0 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XMR/USD | 397.17 | 55.970 | 50.057 | +1.01% | +0.48% | 1.35x | 7.8 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | FIL/USD | 0.4339 | 46.355 | 50.960 | +3.61% | -0.27% | 0.68x | 11.5 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 23/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | PROS/USD | 0.5741 | 38.850 | 42.402 | +1.90% | +0.19% | 0.55x | 3.5 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286355 | 38.042 | 41.525 | +0.73% | +0.06% | 0.62x | 1.4 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DASH/USD | 29.239 | 30.779 | 35.975 | +1.49% | -0.32% | 0.64x | 14.7 | 2026-12-29T16:13:46.312877+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 91.441 | 0.09608 | +0.97% | 1.33x |
| 2 | PENGU/USD | 79.511 | 0.003455 | +0.06% | 0.73x |
| 3 | STRK/USD | 77.901 | 0.05885 | -0.80% | 0.81x |
| 4 | ZEC/USD | 74.172 | 844.25 | -0.28% | 1.28x |
| 5 | NEAR/USD | 59.062 | 2.2282 | -0.17% | 1.19x |
| 6 | CAP/USD | 56.650 | 0.104214 | +0.80% | 0.66x |
| 7 | ALGO/USD | 55.788 | 0.10847 | +0.04% | 1.49x |
| 8 | FIL/USD | 50.960 | 0.4339 | -0.27% | 0.68x |
| 9 | XMR/USD | 50.057 | 397.17 | +0.48% | 1.35x |
| 10 | PROS/USD | 42.402 | 0.5741 | +0.19% | 0.55x |
| 11 | TRX/USD | 41.525 | 0.286355 | +0.06% | 0.62x |
| 12 | DASH/USD | 35.975 | 29.239 | -0.32% | 0.64x |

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

- Persisted scans: 5823; predictions: 55947; observations: 3516525.
- Matured sampled outcomes across 1/6/24/48h: 170302; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52560341308 · **Generation:** 5823 · **Legacy run:** 52560341308
**Main quote time:** 2026-12-29T16:13:53.401077+00:00 · **Legacy report time:** 2026-12-29T16:14:37.665155+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09608 | 99.58 | +0.97% | 1.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD | 0.003455 | 77.05 | +0.06% | 0.73x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 844.25 | 75.56 | -0.28% | 1.28x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.05885 | 72.03 | -0.80% | 0.81x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | ALGO/USD | 0.10847 | 60.90 | +0.04% | 1.49x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.2282 | 60.11 | -0.17% | 1.19x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | CAP/USD | 0.104214 | 57.23 | +0.80% | 0.66x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 8 | XMR/USD | 397.17 | 55.97 | +0.48% | 1.35x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | FIL/USD | 0.4339 | 46.35 | -0.27% | 0.68x | WEAK 23/100 | EXTREME 94/100 | Do nothing |
| 10 | PROS/USD | 0.5741 | 38.85 | +0.19% | 0.55x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 11 | TRX/USD | 0.286355 | 38.04 | +0.06% | 0.62x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | DASH/USD | 29.239 | 30.78 | -0.32% | 0.64x | WEAK 15/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09594 | 89.25 | +0.97% | 1.33x | 13985 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

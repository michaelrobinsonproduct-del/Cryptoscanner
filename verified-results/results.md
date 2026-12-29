# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:44:21.622400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52629334457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3db9c36d741a88025a5dca6c7aa9fcf5da937b10 (atomic ledger/results publication)
**Ledger generation:** 5861 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 869.47 | 104.726 | 97.973 | +6.42% | -1.65% | 3.41x | 3.9 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.05811 | 92.419 | 85.645 | +6.62% | +0.80% | 1.28x | 10.3 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11253 | 89.190 | 91.203 | +5.55% | -0.60% | 1.10x | 5.3 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103675 | 73.033 | 57.580 | +3.90% | +0.09% | 19.61x | 6.1 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1228 | 54.355 | 57.923 | +4.42% | -0.32% | 0.81x | 8.1 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003255 | 52.852 | 55.068 | +2.65% | +0.15% | 0.70x | 9.2 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.3949 | 46.411 | 52.605 | +2.72% | +0.48% | 0.14x | 7.2 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.285738 | 45.241 | 40.850 | +0.51% | -0.27% | 1.58x | 0.2 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 9 | STBL/USD | 0.013354 | 27.066 | 25.805 | +0.41% | +0.04% | 1.11x | 15.7 | 2026-12-29T22:44:12.201180+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.973 | 869.47 | -1.65% | 3.41x |
| 2 | ALGO/USD | 91.203 | 0.11253 | -0.60% | 1.10x |
| 3 | STRK/USD | 85.645 | 0.05811 | +0.80% | 1.28x |
| 4 | PONS/USD | 57.923 | 0.1228 | -0.32% | 0.81x |
| 5 | CAP/USD | 57.580 | 0.103675 | +0.09% | 19.61x |
| 6 | PENGU/USD | 55.068 | 0.003255 | +0.15% | 0.70x |
| 7 | PEARL/USD | 52.605 | 1.3949 | +0.48% | 0.14x |
| 8 | TRX/USD | 40.850 | 0.285738 | -0.27% | 1.58x |
| 9 | STBL/USD | 25.805 | 0.013354 | +0.04% | 1.11x |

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

- Persisted scans: 5861; predictions: 56381; observations: 3539504.
- Matured sampled outcomes across 1/6/24/48h: 171757; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52629334457 · **Generation:** 5861 · **Legacy run:** 52629334457
**Main quote time:** 2026-12-29T22:44:21.622400+00:00 · **Legacy report time:** 2026-12-29T22:45:05.787042+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 869.47 | 104.73 | -1.65% | 3.41x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | STRK/USD ⭐ | 0.05811 | 92.42 | +0.80% | 1.28x | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.11253 | 89.19 | -0.60% | 1.10x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 4 | CAP/USD | 0.103675 | 73.03 | +0.09% | 19.61x | STRONG 82/100 | HIGH 60/100 | Watch |
| 5 | PONS/USD | 0.1228 | 54.36 | -0.32% | 0.81x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | PENGU/USD | 0.003255 | 52.85 | +0.15% | 0.70x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD | 1.3949 | 46.41 | +0.48% | 0.14x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.285738 | 45.24 | -0.27% | 1.58x | WEAK 43/100 | HIGH 61/100 | Watch |
| 9 | STBL/USD | 0.013354 | 27.07 | +0.04% | 1.11x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05822 | 80.11 | +0.19% | 1.01x | 10253 | STRONG 70/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

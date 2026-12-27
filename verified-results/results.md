# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T19:02:07.563932+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52155657006
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5475859a22c1b7c2c281d6c8958d0f057e564f9d (atomic ledger/results publication)
**Ledger generation:** 5598 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.72324 | 83.602 | 76.973 | +4.96% | +0.66% | 1.33x | 2.1 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00345 | 79.130 | 77.704 | +10.26% | -0.40% | 1.34x | 8.7 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04021 | 76.025 | 74.592 | +4.88% | -0.05% | 1.17x | 5.0 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 827.86 | 73.641 | 73.863 | +3.01% | +0.49% | 0.73x | 4.5 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 42.65 | 71.983 | 55.098 | +1.11% | +0.38% | 12.18x | 2.3 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XMR/USD | 399.68 | 69.215 | 70.763 | +2.72% | -0.28% | 0.99x | 6.5 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 50172.1 | 63.983 | 67.400 | +1.77% | +0.08% | 0.62x | 0.0 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 61.1 | 62.399 | 67.967 | +1.97% | +0.13% | 0.38x | 1.6 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1607.79 | 59.752 | 68.129 | +1.88% | +0.06% | 0.13x | 0.1 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 70.1 | 53.597 | 54.528 | +0.88% | +0.26% | 0.78x | 1.4 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TAO/USD | 186.4261 | 53.285 | 55.295 | +0.39% | +0.01% | 0.79x | 4.9 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286516 | 50.521 | 35.429 | +0.28% | +0.02% | 2.87x | 1.5 | 2026-12-27T19:01:59.759658+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.704 | 0.00345 | -0.40% | 1.34x |
| 2 | DGAI/USD | 76.973 | 0.72324 | +0.66% | 1.33x |
| 3 | NIGHT/USD | 74.592 | 0.04021 | -0.05% | 1.17x |
| 4 | ZEC/USD | 73.863 | 827.86 | +0.49% | 0.73x |
| 5 | XMR/USD | 70.763 | 399.68 | -0.28% | 0.99x |
| 6 | ETH/USD | 68.129 | 1607.79 | +0.06% | 0.13x |
| 7 | SOL/USD | 67.967 | 61.1 | +0.13% | 0.38x |
| 8 | XBT/USD | 67.400 | 50172.1 | +0.08% | 0.62x |
| 9 | TAO/USD | 55.295 | 186.4261 | +0.01% | 0.79x |
| 10 | LTC/USD | 55.098 | 42.65 | +0.38% | 12.18x |
| 11 | HYPE/USD | 54.528 | 70.1 | +0.26% | 0.78x |
| 12 | TRX/USD | 35.429 | 0.286516 | +0.02% | 2.87x |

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

- Persisted scans: 5598; predictions: 54048; observations: 3380487.
- Matured sampled outcomes across 1/6/24/48h: 163949; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52155657006 · **Generation:** 5598 · **Legacy run:** 52155657006
**Main quote time:** 2026-12-27T19:02:07.563932+00:00 · **Legacy report time:** 2026-12-27T19:02:38.050284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.72324 | 83.60 | +0.66% | 1.33x | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.00345 | 79.13 | -0.40% | 1.34x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.04021 | 76.03 | -0.05% | 1.17x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 827.86 | 73.64 | +0.49% | 0.73x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD ⭐ | 42.65 | 71.98 | +0.38% | 12.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD | 399.68 | 69.22 | -0.28% | 0.99x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 50172.1 | 63.98 | +0.08% | 0.62x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 61.1 | 62.40 | +0.13% | 0.38x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1607.79 | 59.75 | +0.06% | 0.13x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 70.1 | 53.60 | +0.26% | 0.78x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 11 | TAO/USD | 186.4261 | 53.28 | +0.01% | 0.79x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.286516 | 50.52 | +0.02% | 2.87x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.72315 | 83.02 | +0.66% | 1.33x | 38238 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 42.64 | 65.62 | +0.38% | 12.18x | 9404 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DGAI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

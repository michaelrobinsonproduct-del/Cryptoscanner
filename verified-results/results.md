# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:01:10.428730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52698472111
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1a104693a8c2b058c02bd22fea27acfef6001605 (atomic ledger/results publication)
**Ledger generation:** 5909 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09881 | 117.043 | 95.920 | +10.30% | +1.22% | 2.99x | 8.1 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.0435 | 107.494 | 91.225 | +6.59% | +0.25% | 5.49x | 4.6 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003611 | 98.315 | 88.213 | +10.19% | +0.59% | 1.72x | 8.3 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 934.61 | 92.871 | 98.180 | +8.07% | +0.35% | 0.30x | 3.6 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DASH/USD | 30.851 | 86.689 | 71.447 | +5.64% | +0.05% | 7.90x | 10.4 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 59.92 | 76.484 | 61.484 | +1.05% | +0.00% | 3.85x | 1.7 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SAGA/USD | 0.01167 | 75.314 | 67.164 | +8.96% | -0.43% | 2.03x | 17.2 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | ETH/USD | 1568.47 | 74.465 | 69.454 | +2.10% | -0.03% | 1.52x | 0.5 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 65.48 | 72.670 | 61.800 | +1.08% | -0.14% | 2.16x | 1.5 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVNT/USD | 0.04848 | 68.850 | 65.569 | +7.71% | -0.49% | 1.57x | 20.7 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | WEAK 44/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6006 | 65.746 | 63.047 | +1.94% | -0.05% | 1.29x | 3.7 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | STRK/USD | 0.06269 | 62.330 | 75.695 | +6.83% | -1.31% | 0.32x | 35.2 | 2026-12-30T07:01:02.662352+00:00 | Not calibrated | WEAK 21/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.180 | 934.61 | +0.35% | 0.30x |
| 2 | CC/USD | 95.920 | 0.09881 | +1.22% | 2.99x |
| 3 | NIGHT/USD | 91.225 | 0.0435 | +0.25% | 5.49x |
| 4 | PENGU/USD | 88.213 | 0.003611 | +0.59% | 1.72x |
| 5 | STRK/USD | 75.695 | 0.06269 | -1.31% | 0.32x |
| 6 | DASH/USD | 71.447 | 30.851 | +0.05% | 7.90x |
| 7 | ETH/USD | 69.454 | 1568.47 | -0.03% | 1.52x |
| 8 | SAGA/USD | 67.164 | 0.01167 | -0.43% | 2.03x |
| 9 | AVNT/USD | 65.569 | 0.04848 | -0.49% | 1.57x |
| 10 | UNI/USD | 63.047 | 4.6006 | -0.05% | 1.29x |
| 11 | HYPE/USD | 61.800 | 65.48 | -0.14% | 2.16x |
| 12 | SOL/USD | 61.484 | 59.92 | +0.00% | 3.85x |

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

- Persisted scans: 5909; predictions: 56938; observations: 3568513.
- Matured sampled outcomes across 1/6/24/48h: 173540; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52698472111 · **Generation:** 5909 · **Legacy run:** 52698472111
**Main quote time:** 2026-12-30T07:01:10.428730+00:00 · **Legacy report time:** 2026-12-30T07:01:57.756860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09881 | 117.04 | +1.22% | 2.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.0435 | 107.49 | +0.25% | 5.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD ⭐ | 0.003611 | 98.32 | +0.59% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 934.61 | 92.87 | +0.35% | 0.30x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | DASH/USD | 30.851 | 86.69 | +0.05% | 7.90x | STRONG 83/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 59.92 | 76.48 | +0.00% | 3.85x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | SAGA/USD | 0.01167 | 75.31 | -0.43% | 2.03x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 8 | ETH/USD | 1568.47 | 74.47 | -0.03% | 1.52x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 65.48 | 72.67 | -0.14% | 2.16x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | AVNT/USD | 0.04848 | 68.85 | -0.49% | 1.57x | WEAK 44/100 | EXTREME 85/100 | Do nothing |
| 11 | UNI/USD | 4.6006 | 65.75 | -0.05% | 1.29x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | STRK/USD | 0.06269 | 62.33 | -1.31% | 0.32x | WEAK 21/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0983 | 96.60 | +1.22% | 2.99x | 18196 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04327 | 95.60 | +0.25% | 5.49x | 27115 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD ⭐ | 0.003614 | 85.06 | +0.59% | 1.72x | 10333 | STRONG 93/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** CC/USD, NIGHT/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

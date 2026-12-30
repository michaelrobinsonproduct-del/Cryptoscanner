# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T11:55:57.152126+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52743829220
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 237edefebbfc747afbe6b03a15d5c061b4998952 (atomic ledger/results publication)
**Ledger generation:** 5937 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04405 | 110.821 | 98.864 | +7.94% | -0.61% | 3.44x | 2.3 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09761 | 101.611 | 94.996 | +8.96% | +0.52% | 1.40x | 6.1 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003546 | 100.314 | 95.633 | +8.21% | -0.06% | 1.50x | 2.8 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DASH/USD | 32.396 | 96.200 | 80.752 | +10.93% | +0.09% | 2.55x | 20.4 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4342 | 92.793 | 99.384 | +6.79% | -0.49% | 0.58x | 1.2 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ZEC/USD | 947.41 | 91.844 | 97.995 | +9.55% | -0.18% | 0.48x | 4.0 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11892 | 75.089 | 81.640 | +4.65% | -1.83% | 1.26x | 11.8 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1255 | 73.881 | 79.058 | +7.45% | -0.08% | 0.52x | 8.0 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | OP/USD | 0.06537 | 73.737 | 73.742 | +6.88% | -0.73% | 1.36x | 6.1 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ETH/USD | 1580.99 | 68.951 | 75.382 | +2.92% | -0.30% | 0.51x | 0.1 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75629 | 66.598 | 60.964 | +0.89% | -0.27% | 1.70x | 0.5 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5415 | 66.020 | 65.734 | +4.48% | -0.62% | 1.34x | 1.8 | 2026-12-30T11:55:48.273042+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.384 | 2.4342 | -0.49% | 0.58x |
| 2 | NIGHT/USD | 98.864 | 0.04405 | -0.61% | 3.44x |
| 3 | ZEC/USD | 97.995 | 947.41 | -0.18% | 0.48x |
| 4 | PENGU/USD | 95.633 | 0.003546 | -0.06% | 1.50x |
| 5 | CC/USD | 94.996 | 0.09761 | +0.52% | 1.40x |
| 6 | ALGO/USD | 81.640 | 0.11892 | -1.83% | 1.26x |
| 7 | DASH/USD | 80.752 | 32.396 | +0.09% | 2.55x |
| 8 | ENA/USD | 79.058 | 0.1255 | -0.08% | 0.52x |
| 9 | ETH/USD | 75.382 | 1580.99 | -0.30% | 0.51x |
| 10 | OP/USD | 73.742 | 0.06537 | -0.73% | 1.36x |
| 11 | DOT/USD | 65.734 | 0.5415 | -0.62% | 1.34x |
| 12 | XRP/USD | 60.964 | 0.75629 | -0.27% | 1.70x |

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

- Persisted scans: 5937; predictions: 57274; observations: 3585428.
- Matured sampled outcomes across 1/6/24/48h: 174602; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52743829220 · **Generation:** 5937 · **Legacy run:** 52743829220
**Main quote time:** 2026-12-30T11:55:57.152126+00:00 · **Legacy report time:** 2026-12-30T11:56:33.154384+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04405 | 110.82 | -0.61% | 3.44x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.09761 | 101.61 | +0.52% | 1.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PENGU/USD | 0.003546 | 100.31 | -0.06% | 1.50x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | DASH/USD ⭐ | 32.396 | 96.20 | +0.09% | 2.55x | STRONG 93/100 | HIGH 67/100 | Watch |
| 5 | NEAR/USD | 2.4342 | 92.79 | -0.49% | 0.58x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | ZEC/USD | 947.41 | 91.84 | -0.18% | 0.48x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | ALGO/USD | 0.11892 | 75.09 | -1.83% | 1.26x | WEAK 43/100 | VERY_HIGH 71/100 | Do nothing |
| 8 | ENA/USD | 0.1255 | 73.88 | -0.08% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | OP/USD | 0.06537 | 73.74 | -0.73% | 1.36x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 10 | ETH/USD | 1580.99 | 68.95 | -0.30% | 0.51x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.75629 | 66.60 | -0.27% | 1.70x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5415 | 66.02 | -0.62% | 1.34x | MODERATE 53/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 32.429 | 94.87 | +0.09% | 2.55x | 4485 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.09761 | 91.76 | +0.52% | 1.40x | 17096 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

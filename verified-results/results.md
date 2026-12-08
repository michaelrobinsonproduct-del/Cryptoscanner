# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T18:50:04.194792+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48133826288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa79785919ad230bad51c3882dbb5c3380902e69 (atomic ledger/results publication)
**Ledger generation:** 3440 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 338.75 | 103.897 | 98.671 | +7.25% | -0.08% | 1.56x | 2.7 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.23 | 97.206 | 83.852 | +4.24% | +0.98% | 1.85x | 1.7 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 91.95 | 90.352 | 80.936 | +8.33% | +0.65% | 1.61x | 7.6 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.783e-06 | 89.147 | 82.089 | +5.38% | +0.91% | 1.25x | 5.3 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004175 | 87.247 | 67.229 | +10.65% | +1.23% | 2.38x | 19.2 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 761.02 | 78.720 | 72.287 | +2.89% | +0.44% | 1.42x | 5.9 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79849 | 70.091 | 65.087 | +1.49% | -0.12% | 1.56x | 0.6 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ANTS/USD | 0.2909 | 68.711 | 66.747 | +5.59% | +0.38% | 1.01x | 10.3 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | SOL/USD | 60.76 | 68.508 | 73.838 | +2.81% | +0.61% | 0.16x | 1.6 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.9962 | 64.001 | 68.899 | +2.34% | +0.11% | 0.46x | 5.0 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07252 | 62.978 | 67.291 | +6.18% | -0.26% | 0.70x | 13.8 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | AKT/USD | 0.4205 | 57.870 | 51.919 | +2.91% | +0.26% | 1.46x | 2.4 | 2026-12-08T18:49:55.977705+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 98.671 | 338.75 | -0.08% | 1.56x |
| 2 | HYPE/USD | 83.852 | 60.23 | +0.98% | 1.85x |
| 3 | PEPE/USD | 82.089 | 3.783e-06 | +0.91% | 1.25x |
| 4 | AAVE/USD | 80.936 | 91.95 | +0.65% | 1.61x |
| 5 | SOL/USD | 73.838 | 60.76 | +0.61% | 0.16x |
| 6 | ZEC/USD | 72.287 | 761.02 | +0.44% | 1.42x |
| 7 | NEAR/USD | 68.899 | 2.9962 | +0.11% | 0.46x |
| 8 | SYRUP/USD | 67.291 | 0.07252 | -0.26% | 0.70x |
| 9 | BILL/USD | 67.229 | 0.004175 | +1.23% | 2.38x |
| 10 | ANTS/USD | 66.747 | 0.2909 | +0.38% | 1.01x |
| 11 | XRP/USD | 65.087 | 0.79849 | -0.12% | 1.56x |
| 12 | AKT/USD | 51.919 | 0.4205 | +0.26% | 1.46x |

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

- Persisted scans: 3440; predictions: 32200; observations: 2086094.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34650. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48133826288 · **Generation:** 3440 · **Legacy run:** 48133826288
**Main quote time:** 2026-12-08T18:50:04.194792+00:00 · **Legacy report time:** 2026-12-08T18:50:31.094816+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 338.75 | 103.90 | -0.08% | 1.56x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.23 | 97.21 | +0.98% | 1.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD | 91.95 | 90.35 | +0.65% | 1.61x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD | 3.783e-06 | 89.15 | +0.91% | 1.25x | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | BILL/USD ⭐ | 0.004175 | 87.25 | +1.23% | 2.38x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | ZEC/USD | 761.02 | 78.72 | +0.44% | 1.42x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.79849 | 70.09 | -0.12% | 1.56x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | ANTS/USD | 0.2909 | 68.71 | +0.38% | 1.01x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 9 | SOL/USD | 60.76 | 68.51 | +0.61% | 0.16x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.9962 | 64.00 | +0.11% | 0.46x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | SYRUP/USD | 0.07252 | 62.98 | -0.26% | 0.70x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 12 | AKT/USD | 0.4205 | 57.87 | +0.26% | 1.46x | STRONG 74/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.22 | 100.00 | +1.55% | 2.45x | 14323 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.004172 | 78.96 | +0.51% | 2.74x | 2566 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

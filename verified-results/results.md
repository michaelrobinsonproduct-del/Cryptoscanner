# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T03:05:40.955135+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49059175887
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e18fc5ed9efe65808781ac95eaebc5c6319abf83 (atomic ledger/results publication)
**Ledger generation:** 3964 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.7832 | 76.375 | 60.358 | +0.77% | +0.22% | 2.49x | 0.1 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 57.75 | 73.665 | 62.226 | +1.16% | +0.31% | 1.99x | 1.7 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 3.9374 | 70.182 | 62.329 | +3.99% | +0.22% | 1.68x | 7.1 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.5018 | 66.062 | 56.612 | +1.16% | -0.50% | 2.19x | 4.4 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1472.63 | 62.546 | 62.228 | +1.04% | +0.31% | 0.88x | 0.1 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XLM/USD | 0.124059 | 61.274 | 45.417 | +0.93% | +0.17% | 5.18x | 1.4 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 60.1 | 61.259 | 62.899 | +1.37% | +0.23% | 0.72x | 3.3 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 39.95 | 59.382 | 55.680 | +0.28% | -0.20% | 1.47x | 2.5 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 47988 | 57.466 | 60.655 | +0.81% | +0.19% | 0.58x | 0.0 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 723.03 | 56.075 | 61.513 | +1.27% | -0.10% | 0.51x | 4.7 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.85029 | 55.348 | 53.323 | +2.94% | +0.60% | 0.90x | 23.8 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | CC/USD | 0.06999 | 45.515 | 31.157 | +0.30% | -0.13% | 2.71x | 8.6 | 2026-12-13T03:05:34.096913+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 62.899 | 60.1 | +0.23% | 0.72x |
| 2 | UNI/USD | 62.329 | 3.9374 | +0.22% | 1.68x |
| 3 | ETH/USD | 62.228 | 1472.63 | +0.31% | 0.88x |
| 4 | SOL/USD | 62.226 | 57.75 | +0.31% | 1.99x |
| 5 | ZEC/USD | 61.513 | 723.03 | -0.10% | 0.51x |
| 6 | XBT/USD | 60.655 | 47988 | +0.19% | 0.58x |
| 7 | XRP/USD | 60.358 | 0.7832 | +0.22% | 2.49x |
| 8 | NEAR/USD | 56.612 | 2.5018 | -0.50% | 2.19x |
| 9 | LTC/USD | 55.680 | 39.95 | -0.20% | 1.47x |
| 10 | DGAI/USD | 53.323 | 0.85029 | +0.60% | 0.90x |
| 11 | XLM/USD | 45.417 | 0.124059 | +0.17% | 5.18x |
| 12 | CC/USD | 31.157 | 0.06999 | -0.13% | 2.71x |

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

- Persisted scans: 3964; predictions: 37796; observations: 2398684.
- Matured sampled outcomes across 1/6/24/48h: 110284; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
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

**Writer:** 49059175887 · **Generation:** 3964 · **Legacy run:** 49059175887
**Main quote time:** 2026-12-13T03:05:40.955135+00:00 · **Legacy report time:** 2026-12-13T03:06:22.693418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7832 | 76.38 | +0.22% | 2.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 57.75 | 73.67 | +0.31% | 1.99x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.9374 | 70.18 | +0.22% | 1.68x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.5018 | 66.06 | -0.50% | 2.19x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1472.63 | 62.55 | +0.31% | 0.88x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD | 0.124059 | 61.27 | +0.17% | 5.18x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 60.1 | 61.26 | +0.23% | 0.72x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 39.95 | 59.38 | -0.20% | 1.47x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 47988 | 57.47 | +0.19% | 0.58x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 723.03 | 56.08 | -0.10% | 0.51x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DGAI/USD | 0.85029 | 55.35 | +0.60% | 0.90x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 12 | CC/USD | 0.06999 | 45.51 | -0.13% | 2.71x | MODERATE 53/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9374 | 77.98 | +0.22% | 1.68x | 5985 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.78323 | 65.42 | +0.22% | 2.49x | 14778 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 57.76 | 64.04 | +0.31% | 1.99x | 24753 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD | 0.551 | 58.87 | +0.40% | 1.40x | 7141 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XRP/USD, SOL/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

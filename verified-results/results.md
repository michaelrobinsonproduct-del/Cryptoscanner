# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T02:09:26.382079+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47016773543
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 03f0ec8875c138345eb19c140c78823311f7a3c1 (atomic ledger/results publication)
**Ledger generation:** 2804 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 780.97 | 79.285 | 62.925 | +1.43% | +0.27% | 3.85x | 4.2 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.93279 | 75.152 | 59.836 | +0.70% | +0.06% | 9.63x | 0.1 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 392.49 | 73.177 | 56.546 | +1.00% | +0.33% | 3.67x | 11.0 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.6655 | 71.676 | 56.451 | +1.11% | +0.04% | 3.77x | 1.5 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1668.26 | 70.325 | 64.708 | +1.39% | +0.12% | 1.50x | 0.1 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 71.32 | 66.032 | 62.642 | +1.19% | +0.08% | 1.30x | 1.4 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121225 | 58.599 | 56.129 | +0.31% | +0.04% | 1.23x | 2.1 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 59540.6 | 58.206 | 63.015 | +1.15% | +0.15% | 0.44x | 0.0 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.07569 | 51.608 | 36.081 | +0.29% | +0.11% | 3.34x | 2.6 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | NEAR/USD | 3.1669 | 51.275 | 58.925 | +0.81% | +0.00% | 0.23x | 3.5 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00924 | 47.461 | 56.371 | +2.10% | -0.11% | 0.16x | 10.8 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | LINK/USD | 8.92293 | 46.068 | 48.298 | +0.89% | +0.24% | 0.66x | 2.4 | 2026-12-03T02:09:19.670015+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 64.708 | 1668.26 | +0.12% | 1.50x |
| 2 | XBT/USD | 63.015 | 59540.6 | +0.15% | 0.44x |
| 3 | ZEC/USD | 62.925 | 780.97 | +0.27% | 3.85x |
| 4 | SOL/USD | 62.642 | 71.32 | +0.08% | 1.30x |
| 5 | XRP/USD | 59.836 | 0.93279 | +0.06% | 9.63x |
| 6 | NEAR/USD | 58.925 | 3.1669 | +0.00% | 0.23x |
| 7 | XMR/USD | 56.546 | 392.49 | +0.33% | 3.67x |
| 8 | SUI/USD | 56.451 | 0.6655 | +0.04% | 3.77x |
| 9 | MON/USD | 56.371 | 0.00924 | -0.11% | 0.16x |
| 10 | XLM/USD | 56.129 | 0.121225 | +0.04% | 1.23x |
| 11 | LINK/USD | 48.298 | 8.92293 | +0.24% | 0.66x |
| 12 | CC/USD | 36.081 | 0.07569 | +0.11% | 3.34x |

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

- Persisted scans: 2804; predictions: 25689; observations: 1700529.
- Matured sampled outcomes across 1/6/24/48h: 71438; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 363 (sampled only; not a success-rate estimate).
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

**Writer:** 47016773543 · **Generation:** 2804 · **Legacy run:** 47016773543
**Main quote time:** 2026-12-03T02:09:26.382079+00:00 · **Legacy report time:** 2026-12-03T02:10:20.339330+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 780.97 | 79.28 | +0.27% | 3.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD | 0.93279 | 75.15 | +0.06% | 9.63x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 392.49 | 73.18 | +0.33% | 3.67x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6655 | 71.68 | +0.04% | 3.77x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1668.26 | 70.33 | +0.12% | 1.50x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 71.32 | 66.03 | +0.08% | 1.30x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD | 0.121225 | 58.60 | +0.04% | 1.23x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 59540.6 | 58.21 | +0.15% | 0.44x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.07569 | 51.61 | +0.11% | 3.34x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | NEAR/USD | 3.1669 | 51.28 | +0.00% | 0.23x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00924 | 47.46 | -0.11% | 0.16x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | LINK/USD | 8.92293 | 46.07 | +0.24% | 0.66x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 780.97 | 74.87 | +0.50% | 4.13x | 20586 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1666.03 | 72.65 | +0.07% | 6.47x | 38555 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6655 | 67.33 | +0.12% | 4.68x | 4353 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 4.8314 | 61.28 | +0.10% | 1.52x | 4262 | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 392.78 | 59.55 | +0.35% | 2.58x | 12268 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, XMR/USD, SUI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

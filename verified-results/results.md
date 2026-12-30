# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:58:49.633337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52666588588
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44db19d7a1b4017109cd3d59cc31ff2af9973552 (atomic ledger/results publication)
**Ledger generation:** 5886 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06307 | 94.281 | 83.211 | +7.48% | -0.79% | 8.22x | 17.4 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 881.53 | 87.519 | 66.411 | +1.93% | +1.22% | 6.32x | 4.2 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 36.466 | 83.719 | 66.689 | +2.28% | +0.41% | 2.85x | 8.5 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.09357 | 80.692 | 77.521 | +4.45% | +0.60% | 1.02x | 10.7 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 48203 | 73.207 | 57.613 | +0.37% | +0.12% | 4.49x | 0.0 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.03239 | 72.018 | 62.479 | +5.37% | +0.31% | 1.80x | 15.4 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | NEAR/USD | 2.3013 | 69.863 | 59.086 | +0.96% | +0.26% | 1.95x | 5.2 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | UNI/USD | 4.5338 | 61.951 | 47.250 | +0.46% | -0.06% | 4.79x | 6.2 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.00338 | 61.591 | 62.677 | +3.14% | +0.12% | 0.83x | 5.9 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 65.25 | 58.417 | 59.313 | +0.73% | +0.57% | 0.62x | 1.5 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1544.4 | 58.009 | 57.575 | +0.53% | +0.13% | 0.98x | 2.3 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04198 | 57.546 | 58.012 | +2.87% | +0.07% | 0.92x | 16.7 | 2026-12-30T02:58:41.704201+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.211 | 0.06307 | -0.79% | 8.22x |
| 2 | CC/USD | 77.521 | 0.09357 | +0.60% | 1.02x |
| 3 | VVV/USD | 66.689 | 36.466 | +0.41% | 2.85x |
| 4 | ZEC/USD | 66.411 | 881.53 | +1.22% | 6.32x |
| 5 | PENGU/USD | 62.677 | 0.00338 | +0.12% | 0.83x |
| 6 | ZAMA/USD | 62.479 | 0.03239 | +0.31% | 1.80x |
| 7 | HYPE/USD | 59.313 | 65.25 | +0.57% | 0.62x |
| 8 | NEAR/USD | 59.086 | 2.3013 | +0.26% | 1.95x |
| 9 | NIGHT/USD | 58.012 | 0.04198 | +0.07% | 0.92x |
| 10 | XBT/USD | 57.613 | 48203 | +0.12% | 4.49x |
| 11 | ETH/USD | 57.575 | 1544.4 | +0.13% | 0.98x |
| 12 | UNI/USD | 47.250 | 4.5338 | -0.06% | 4.79x |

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

- Persisted scans: 5886; predictions: 56664; observations: 3554608.
- Matured sampled outcomes across 1/6/24/48h: 172662; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52666588588 · **Generation:** 5886 · **Legacy run:** 52666588588
**Main quote time:** 2026-12-30T02:58:49.633337+00:00 · **Legacy report time:** 2026-12-30T02:59:30.067687+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06307 | 94.28 | -0.79% | 8.22x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD ⭐ | 881.53 | 87.52 | +1.22% | 6.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 36.466 | 83.72 | +0.41% | 2.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.09357 | 80.69 | +0.60% | 1.02x | STRONG 80/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD ⭐ | 48203 | 73.21 | +0.12% | 4.49x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | ZAMA/USD ⭐ | 0.03239 | 72.02 | +0.31% | 1.80x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 7 | NEAR/USD ⭐ | 2.3013 | 69.86 | +0.26% | 1.95x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | UNI/USD | 4.5338 | 61.95 | -0.06% | 4.79x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | PENGU/USD | 0.00338 | 61.59 | +0.12% | 0.83x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 65.25 | 58.42 | +0.57% | 0.62x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1544.4 | 58.01 | +0.13% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 12 | NIGHT/USD | 0.04198 | 57.55 | +0.07% | 0.92x | WEAK 44/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09365 | 97.76 | +0.60% | 1.02x | 16616 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | ZAMA/USD ⭐ | 0.0324 | 75.71 | +0.31% | 1.80x | 4316 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 36.434 | 74.79 | +0.41% | 2.85x | 14301 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 879.97 | 72.16 | +1.22% | 6.32x | 49629 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 48159.4 | 63.72 | +0.12% | 4.49x | 122569 | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2965 | 55.93 | +0.26% | 1.95x | 15764 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 7 | INJ/USD | 4.957 | 41.80 | +0.47% | 1.09x | 3329 | MODERATE 56/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, VVV/USD, CC/USD, XBT/USD, ZAMA/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

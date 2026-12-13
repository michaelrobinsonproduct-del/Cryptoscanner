# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T02:55:19.074838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49058341638
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 741ad3520bdd56d0759e7885ecc88a6adbad6da6 (atomic ledger/results publication)
**Ledger generation:** 3963 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5077 | 73.398 | 58.019 | +1.40% | +0.08% | 7.23x | 4.0 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.01 | 64.404 | 61.835 | +1.21% | +0.08% | 1.22x | 3.3 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5482 | 60.307 | 44.210 | +1.88% | +0.22% | 2.62x | 1.8 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ZEC/USD | 724.63 | 58.001 | 64.535 | +1.49% | +0.20% | 0.25x | 1.8 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XLM/USD | 0.12379 | 57.905 | 44.315 | +0.71% | +0.11% | 2.30x | 0.4 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9161 | 56.773 | 57.550 | +3.42% | -0.53% | 1.19x | 8.7 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1468.55 | 56.528 | 60.268 | +0.76% | +0.06% | 0.59x | 0.1 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.6 | 55.635 | 60.385 | +0.89% | +0.05% | 0.50x | 1.7 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.20384 | 54.754 | 52.328 | +1.08% | -0.08% | 1.28x | 1.9 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480891 | 54.602 | 44.604 | +1.11% | +0.03% | 1.98x | 0.9 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 47900.7 | 53.189 | 59.372 | +0.63% | +0.06% | 0.35x | 0.0 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78142 | 50.018 | 58.179 | +0.55% | +0.01% | 0.18x | 1.3 | 2026-12-13T02:55:11.199817+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 64.535 | 724.63 | +0.20% | 0.25x |
| 2 | HYPE/USD | 61.835 | 60.01 | +0.08% | 1.22x |
| 3 | SOL/USD | 60.385 | 57.6 | +0.05% | 0.50x |
| 4 | ETH/USD | 60.268 | 1468.55 | +0.06% | 0.59x |
| 5 | XBT/USD | 59.372 | 47900.7 | +0.06% | 0.35x |
| 6 | XRP/USD | 58.179 | 0.78142 | +0.01% | 0.18x |
| 7 | NEAR/USD | 58.019 | 2.5077 | +0.08% | 7.23x |
| 8 | UNI/USD | 57.550 | 3.9161 | -0.53% | 1.19x |
| 9 | LINK/USD | 52.328 | 7.20384 | -0.08% | 1.28x |
| 10 | XDG/USD | 44.604 | 0.0480891 | +0.03% | 1.98x |
| 11 | XLM/USD | 44.315 | 0.12379 | +0.11% | 2.30x |
| 12 | DOT/USD | 44.210 | 0.5482 | +0.22% | 2.62x |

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

- Persisted scans: 3963; predictions: 37784; observations: 2398082.
- Matured sampled outcomes across 1/6/24/48h: 110238; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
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

**Writer:** 49058341638 · **Generation:** 3963 · **Legacy run:** 49058341638
**Main quote time:** 2026-12-13T02:55:19.074838+00:00 · **Legacy report time:** 2026-12-13T02:55:57.091814+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5077 | 73.40 | +0.08% | 7.23x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.01 | 64.40 | +0.08% | 1.22x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 3 | DOT/USD | 0.5482 | 60.31 | +0.22% | 2.62x | STRONG 85/100 | HIGH 60/100 | Watch |
| 4 | ZEC/USD | 724.63 | 58.00 | +0.20% | 0.25x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | XLM/USD | 0.12379 | 57.91 | +0.11% | 2.30x | STRONG 74/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 3.9161 | 56.77 | -0.53% | 1.19x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1468.55 | 56.53 | +0.06% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.6 | 55.64 | +0.05% | 0.50x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.20384 | 54.75 | -0.08% | 1.28x | WEAK 37/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0480891 | 54.60 | +0.03% | 1.98x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 47900.7 | 53.19 | +0.06% | 0.35x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.78142 | 50.02 | +0.01% | 0.18x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5072 | 65.94 | +0.08% | 7.23x | 7764 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.07 | 65.57 | +0.08% | 1.22x | 6625 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | GIGA/USD | 0.001456 | 60.09 | +0.07% | 1.58x | 7227 | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

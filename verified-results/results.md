# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:15:32.179529+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48687803485
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6c6296ac80011cb7974952bfaa7f158c02cb221 (atomic ledger/results publication)
**Ledger generation:** 3740 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04404 | 82.264 | 61.770 | +4.51% | +1.10% | 3.76x | 22.7 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5772 | 71.746 | 56.486 | +1.23% | +0.05% | 9.42x | 3.5 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.24353 | 68.623 | 54.424 | +0.98% | -0.16% | 3.17x | 2.3 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1460.31 | 68.161 | 60.800 | +0.83% | -0.11% | 1.79x | 0.1 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 751.3 | 67.238 | 55.339 | +0.47% | -0.62% | 3.46x | 5.9 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 58.5 | 64.389 | 60.789 | +0.95% | -0.10% | 1.41x | 1.7 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78406 | 62.431 | 57.981 | +0.48% | +0.01% | 1.44x | 0.8 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TAO/USD | 145.1648 | 60.692 | 45.615 | +0.35% | +0.11% | 2.45x | 7.4 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 3.7641 | 57.431 | 41.447 | +0.93% | +0.20% | 6.69x | 3.7 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.6456 | 57.167 | 59.380 | +1.03% | -0.20% | 0.88x | 5.7 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XBT/USD | 47275.8 | 56.854 | 60.945 | +0.85% | -0.08% | 0.63x | 0.0 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.648 | 52.618 | 46.109 | +1.16% | -0.05% | 1.68x | 3.5 | 2026-12-11T01:15:23.624839+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 61.770 | 0.04404 | +1.10% | 3.76x |
| 2 | XBT/USD | 60.945 | 47275.8 | -0.08% | 0.63x |
| 3 | ETH/USD | 60.800 | 1460.31 | -0.11% | 1.79x |
| 4 | SOL/USD | 60.789 | 58.5 | -0.10% | 1.41x |
| 5 | NEAR/USD | 59.380 | 2.6456 | -0.20% | 0.88x |
| 6 | XRP/USD | 57.981 | 0.78406 | +0.01% | 1.44x |
| 7 | SUI/USD | 56.486 | 0.5772 | +0.05% | 9.42x |
| 8 | ZEC/USD | 55.339 | 751.3 | -0.62% | 3.46x |
| 9 | LINK/USD | 54.424 | 7.24353 | -0.16% | 3.17x |
| 10 | AVAX/USD | 46.109 | 5.648 | -0.05% | 1.68x |
| 11 | TAO/USD | 45.615 | 145.1648 | +0.11% | 2.45x |
| 12 | UNI/USD | 41.447 | 3.7641 | +0.20% | 6.69x |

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

- Persisted scans: 3740; predictions: 35142; observations: 2264411.
- Matured sampled outcomes across 1/6/24/48h: 99967; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 656 (sampled only; not a success-rate estimate).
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

**Writer:** 48687803485 · **Generation:** 3740 · **Legacy run:** 48687803485
**Main quote time:** 2026-12-11T01:15:32.179529+00:00 · **Legacy report time:** 2026-12-11T01:16:07.702590+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04404 | 82.26 | +1.10% | 3.76x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5772 | 71.75 | +0.05% | 9.42x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.24353 | 68.62 | -0.16% | 3.17x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1460.31 | 68.16 | -0.11% | 1.79x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 751.3 | 67.24 | -0.62% | 3.46x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 58.5 | 64.39 | -0.10% | 1.41x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.78406 | 62.43 | +0.01% | 1.44x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 145.1648 | 60.69 | +0.11% | 2.45x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 3.7641 | 57.43 | +0.20% | 6.69x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.6456 | 57.17 | -0.20% | 0.88x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | XBT/USD | 47275.8 | 56.85 | -0.08% | 0.63x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.648 | 52.62 | -0.05% | 1.68x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04424 | 88.28 | +1.10% | 3.76x | 7126 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SENT/USD | 0.023568 | 64.96 | +1.83% | 2.50x | 3360 | STRONG 87/100 | HIGH 67/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5772 | 64.73 | +0.05% | 9.42x | 4724 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T01:47:24.237444+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52656330251
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d98662cfdc98fcdbd1502630769ea8e8c03e24a (atomic ledger/results publication)
**Ledger generation:** 5879 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZAMA/USD | 0.03219 | 83.126 | 63.911 | +4.72% | +0.84% | 4.22x | 3.1 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09328 | 72.156 | 79.320 | +4.13% | -0.67% | 0.62x | 1.1 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06141 | 66.577 | 68.527 | +4.65% | +1.17% | 0.22x | 19.6 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 59.49 | 64.747 | 56.402 | +0.32% | -0.05% | 1.86x | 1.7 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 872.27 | 64.214 | 60.383 | +0.86% | -0.08% | 1.42x | 1.3 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.15 | 63.675 | 57.464 | +0.57% | +0.31% | 1.47x | 3.1 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 48197.5 | 62.168 | 57.533 | +0.36% | +0.14% | 1.39x | 0.0 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TAO/USD | 180.7732 | 61.959 | 65.159 | +2.05% | -0.08% | 0.72x | 8.4 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.3237 | 57.431 | 66.420 | +1.94% | -0.41% | 0.30x | 4.3 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | VVV/USD | 36.07 | 57.336 | 62.890 | +1.17% | +0.11% | 0.39x | 0.6 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04149 | 57.264 | 56.663 | +1.67% | +0.05% | 1.04x | 2.4 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AAVE/USD | 91.23 | 54.883 | 41.413 | +0.72% | -0.31% | 3.17x | 3.3 | 2026-12-30T01:47:15.837255+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 79.320 | 0.09328 | -0.67% | 0.62x |
| 2 | STRK/USD | 68.527 | 0.06141 | +1.17% | 0.22x |
| 3 | NEAR/USD | 66.420 | 2.3237 | -0.41% | 0.30x |
| 4 | TAO/USD | 65.159 | 180.7732 | -0.08% | 0.72x |
| 5 | ZAMA/USD | 63.911 | 0.03219 | +0.84% | 4.22x |
| 6 | VVV/USD | 62.890 | 36.07 | +0.11% | 0.39x |
| 7 | ZEC/USD | 60.383 | 872.27 | -0.08% | 1.42x |
| 8 | XBT/USD | 57.533 | 48197.5 | +0.14% | 1.39x |
| 9 | HYPE/USD | 57.464 | 65.15 | +0.31% | 1.47x |
| 10 | NIGHT/USD | 56.663 | 0.04149 | +0.05% | 1.04x |
| 11 | SOL/USD | 56.402 | 59.49 | -0.05% | 1.86x |
| 12 | AAVE/USD | 41.413 | 91.23 | -0.31% | 3.17x |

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

- Persisted scans: 5879; predictions: 56582; observations: 3550379.
- Matured sampled outcomes across 1/6/24/48h: 172398; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1155 (sampled only; not a success-rate estimate).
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

**Writer:** 52656330251 · **Generation:** 5879 · **Legacy run:** 52656330251
**Main quote time:** 2026-12-30T01:47:24.237444+00:00 · **Legacy report time:** 2026-12-30T01:47:58.420644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03219 | 83.13 | +0.84% | 4.22x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | CC/USD | 0.09328 | 72.16 | -0.67% | 0.62x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.06141 | 66.58 | +1.17% | 0.22x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 59.49 | 64.75 | -0.05% | 1.86x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 872.27 | 64.21 | -0.08% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD ⭐ | 65.15 | 63.67 | +0.31% | 1.47x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 48197.5 | 62.17 | +0.14% | 1.39x | STRONG 76/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 180.7732 | 61.96 | -0.08% | 0.72x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.3237 | 57.43 | -0.41% | 0.30x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | VVV/USD | 36.07 | 57.34 | +0.11% | 0.39x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | NIGHT/USD | 0.04149 | 57.26 | +0.05% | 1.04x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | AAVE/USD | 91.23 | 54.88 | -0.31% | 3.17x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03225 | 90.79 | +0.84% | 4.22x | 3841 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PENGU/USD | 0.003329 | 59.13 | +0.42% | 1.07x | 8322 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 48134.5 | 56.74 | +0.14% | 1.39x | 122763 | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 65.17 | 55.88 | +0.31% | 1.47x | 19038 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZAMA/USD, HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

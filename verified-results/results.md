# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:08:58.266804+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52667938807
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc49a832b95dafc770d298b0824a16ecd6d1f934 (atomic ledger/results publication)
**Ledger generation:** 5887 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09382 | 84.116 | 82.278 | +4.73% | +0.41% | 0.98x | 5.3 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06307 | 78.863 | 82.418 | +7.48% | -1.09% | 1.19x | 19.1 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.03253 | 78.186 | 65.693 | +5.82% | +1.12% | 1.69x | 15.4 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 36.199 | 75.879 | 62.938 | +1.53% | -0.41% | 4.81x | 5.5 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 181.5936 | 67.907 | 66.744 | +2.52% | +1.24% | 0.50x | 11.8 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ZEC/USD | 883.11 | 65.904 | 67.805 | +2.11% | +0.48% | 0.57x | 4.0 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04216 | 64.503 | 65.420 | +3.31% | +0.26% | 0.78x | 7.1 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.003378 | 62.297 | 62.316 | +3.08% | +0.30% | 0.85x | 5.9 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1545.75 | 61.121 | 59.000 | +0.62% | +0.38% | 1.02x | 0.7 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.295 | 59.560 | 57.144 | +0.68% | +0.81% | 0.84x | 5.2 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 48211.9 | 58.313 | 57.743 | +0.39% | +0.42% | 0.85x | 0.0 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 65.16 | 56.297 | 58.339 | +0.59% | +0.51% | 0.54x | 1.5 | 2026-12-30T03:08:50.449608+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 82.418 | 0.06307 | -1.09% | 1.19x |
| 2 | CC/USD | 82.278 | 0.09382 | +0.41% | 0.98x |
| 3 | ZEC/USD | 67.805 | 883.11 | +0.48% | 0.57x |
| 4 | TAO/USD | 66.744 | 181.5936 | +1.24% | 0.50x |
| 5 | ZAMA/USD | 65.693 | 0.03253 | +1.12% | 1.69x |
| 6 | NIGHT/USD | 65.420 | 0.04216 | +0.26% | 0.78x |
| 7 | VVV/USD | 62.938 | 36.199 | -0.41% | 4.81x |
| 8 | PENGU/USD | 62.316 | 0.003378 | +0.30% | 0.85x |
| 9 | ETH/USD | 59.000 | 1545.75 | +0.38% | 1.02x |
| 10 | HYPE/USD | 58.339 | 65.16 | +0.51% | 0.54x |
| 11 | XBT/USD | 57.743 | 48211.9 | +0.42% | 0.85x |
| 12 | NEAR/USD | 57.144 | 2.295 | +0.81% | 0.84x |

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

- Persisted scans: 5887; predictions: 56676; observations: 3555213.
- Matured sampled outcomes across 1/6/24/48h: 172696; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52667938807 · **Generation:** 5887 · **Legacy run:** 52667938807
**Main quote time:** 2026-12-30T03:08:58.266804+00:00 · **Legacy report time:** 2026-12-30T03:09:35.583023+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09382 | 84.12 | +0.41% | 0.98x | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD | 0.06307 | 78.86 | -1.09% | 1.19x | WEAK 44/100 | VERY_HIGH 78/100 | Watch |
| 3 | ZAMA/USD ⭐ | 0.03253 | 78.19 | +1.12% | 1.69x | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | VVV/USD | 36.199 | 75.88 | -0.41% | 4.81x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 181.5936 | 67.91 | +1.24% | 0.50x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 6 | ZEC/USD | 883.11 | 65.90 | +0.48% | 0.57x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.04216 | 64.50 | +0.26% | 0.78x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | PENGU/USD | 0.003378 | 62.30 | +0.30% | 0.85x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD ⭐ | 1545.75 | 61.12 | +0.38% | 1.02x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | NEAR/USD | 2.295 | 59.56 | +0.81% | 0.84x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 48211.9 | 58.31 | +0.42% | 0.85x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 65.16 | 56.30 | +0.51% | 0.54x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.0325 | 77.70 | +1.12% | 1.69x | 4315 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 2 | XRP/USD | 0.75044 | 60.62 | +0.30% | 3.31x | 20151 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1545.12 | 56.71 | +0.38% | 1.02x | 36898 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZAMA/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:59:24.969785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49620642789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05958cc006728347e8fb5640418619a4a015d1fb (atomic ledger/results publication)
**Ledger generation:** 4282 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09871 | 102.835 | 94.424 | +8.47% | +0.18% | 1.75x | 11.2 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.07285 | 88.872 | 68.408 | +4.15% | +1.09% | 7.10x | 1.4 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04542 | 85.969 | 81.238 | +7.30% | +0.18% | 1.39x | 17.6 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.64 | 84.188 | 85.468 | +4.46% | -0.31% | 1.03x | 1.6 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CRV/USD | 0.12233 | 82.446 | 63.681 | +4.92% | +0.75% | 2.52x | 12.3 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | STRONG 91/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | VVV/USD | 22.776 | 80.163 | 85.939 | +5.84% | -0.86% | 0.85x | 8.8 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.05749 | 65.334 | 69.323 | +5.47% | +0.19% | 0.51x | 13.9 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LINK/USD | 7.0288 | 61.340 | 66.311 | +2.02% | -0.11% | 0.56x | 5.6 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75025 | 60.240 | 59.440 | +0.65% | -0.05% | 1.10x | 0.3 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | QNT/USD | 114.67 | 57.590 | 66.359 | +3.13% | -0.23% | 0.24x | 7.0 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 2.117 | 57.193 | 66.941 | +6.38% | -0.65% | 0.35x | 18.9 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | TAO/USD | 145.051 | 55.542 | 55.061 | +0.50% | -0.09% | 1.09x | 6.8 | 2026-12-15T18:59:16.350255+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.424 | 0.09871 | +0.18% | 1.75x |
| 2 | VVV/USD | 85.939 | 22.776 | -0.86% | 0.85x |
| 3 | HYPE/USD | 85.468 | 63.64 | -0.31% | 1.03x |
| 4 | STRK/USD | 81.238 | 0.04542 | +0.18% | 1.39x |
| 5 | FARTCOIN/USD | 69.323 | 0.05749 | +0.19% | 0.51x |
| 6 | CC/USD | 68.408 | 0.07285 | +1.09% | 7.10x |
| 7 | LIGHTER/USD | 66.941 | 2.117 | -0.65% | 0.35x |
| 8 | QNT/USD | 66.359 | 114.67 | -0.23% | 0.24x |
| 9 | LINK/USD | 66.311 | 7.0288 | -0.11% | 0.56x |
| 10 | CRV/USD | 63.681 | 0.12233 | +0.75% | 2.52x |
| 11 | XRP/USD | 59.440 | 0.75025 | -0.05% | 1.10x |
| 12 | TAO/USD | 55.061 | 145.051 | -0.09% | 1.09x |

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

- Persisted scans: 4282; predictions: 41296; observations: 2589529.
- Matured sampled outcomes across 1/6/24/48h: 122237; gap abstentions: 38169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49620642789 · **Generation:** 4282 · **Legacy run:** 49620642789
**Main quote time:** 2026-12-15T18:59:24.969785+00:00 · **Legacy report time:** 2026-12-15T18:59:59.245991+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09871 | 102.84 | +0.18% | 1.75x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.07285 | 88.87 | +1.09% | 7.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.04542 | 85.97 | +0.18% | 1.39x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 63.64 | 84.19 | -0.31% | 1.03x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | CRV/USD ⭐ | 0.12233 | 82.45 | +0.75% | 2.52x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | VVV/USD | 22.776 | 80.16 | -0.86% | 0.85x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | FARTCOIN/USD | 0.05749 | 65.33 | +0.19% | 0.51x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 8 | LINK/USD | 7.0288 | 61.34 | -0.11% | 0.56x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.75025 | 60.24 | -0.05% | 1.10x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | QNT/USD | 114.67 | 57.59 | -0.23% | 0.24x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LIGHTER/USD | 2.117 | 57.19 | -0.65% | 0.35x | WEAK 29/100 | EXTREME 87/100 | Do nothing |
| 12 | TAO/USD | 145.051 | 55.54 | -0.09% | 1.09x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.6293 | 90.44 | +0.85% | 1.04x | 7584 | STRONG 80/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09869 | 88.55 | +0.18% | 1.75x | 12713 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.07296 | 87.33 | +1.09% | 7.10x | 8013 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ICNT/USD | 0.4617 | 87.29 | +4.92% | 2.63x | 4456 | STRONG 84/100 | EXTREME 92/100 | Do nothing |
| 5 | CRV/USD ⭐ | 0.1228 | 81.62 | +0.75% | 2.52x | 4714 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.04579 | 81.17 | +0.18% | 1.39x | 10187 | STRONG 71/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** ALGO/USD, CC/USD, STRK/USD, CRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

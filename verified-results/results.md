# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:14:40.808036+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48469826618
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1f265b66b480316c6e9d74a3932c7435310ba319 (atomic ledger/results publication)
**Ledger generation:** 3629 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0886 | 64.273 | 54.842 | +1.96% | +1.37% | 1.26x | 11.3 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 25.542 | 62.883 | 65.480 | +2.76% | +0.67% | 0.41x | 9.4 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 806.33 | 60.469 | 61.887 | +1.46% | +0.95% | 0.38x | 6.7 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 361.59 | 59.730 | 60.068 | +1.22% | -0.26% | 1.10x | 6.9 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TAO/USD | 151.1224 | 53.027 | 57.141 | +0.66% | +0.12% | 0.53x | 5.0 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.08049 | 52.786 | 63.667 | +4.67% | -1.78% | 0.80x | 23.5 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5419 | 43.599 | 48.261 | +0.63% | +0.00% | 0.53x | 1.8 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.0415 | 36.980 | 42.976 | +2.09% | +0.58% | 0.11x | 4.8 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | MON/USD | 0.00745 | 26.218 | 25.074 | +0.27% | +0.27% | 0.98x | 26.8 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | EUL/USD | 0.73 | 14.066 | 22.995 | +0.41% | -1.88% | 1.05x | 21.9 | 2026-12-10T04:14:33.059677+00:00 | Not calibrated | WEAK 7/100 | EXTREME 96/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.480 | 25.542 | +0.67% | 0.41x |
| 2 | TRUST/USD | 63.667 | 0.08049 | -1.78% | 0.80x |
| 3 | ZEC/USD | 61.887 | 806.33 | +0.95% | 0.38x |
| 4 | XMR/USD | 60.068 | 361.59 | -0.26% | 1.10x |
| 5 | TAO/USD | 57.141 | 151.1224 | +0.12% | 0.53x |
| 6 | FET/USD | 54.842 | 0.0886 | +1.37% | 1.26x |
| 7 | DOT/USD | 48.261 | 0.5419 | +0.00% | 0.53x |
| 8 | ZAMA/USD | 42.976 | 0.0415 | +0.58% | 0.11x |
| 9 | MON/USD | 25.074 | 0.00745 | +0.27% | 0.98x |
| 10 | EUL/USD | 22.995 | 0.73 | -1.88% | 1.05x |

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

- Persisted scans: 3629; predictions: 34115; observations: 2198708.
- Matured sampled outcomes across 1/6/24/48h: 96093; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 638 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48469826618 · **Generation:** 3629 · **Legacy run:** 48469826618
**Main quote time:** 2026-12-10T04:14:40.808036+00:00 · **Legacy report time:** 2026-12-10T04:15:16.753835+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0886 | 64.27 | +1.37% | 1.26x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 25.542 | 62.88 | +0.67% | 0.41x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 806.33 | 60.47 | +0.95% | 0.38x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 361.59 | 59.73 | -0.26% | 1.10x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | TAO/USD | 151.1224 | 53.03 | +0.12% | 0.53x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRUST/USD | 0.08049 | 52.79 | -1.78% | 0.80x | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing |
| 7 | DOT/USD | 0.5419 | 43.60 | +0.00% | 0.53x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZAMA/USD | 0.0415 | 36.98 | +0.58% | 0.11x | MODERATE 48/100 | VERY_HIGH 82/100 | Watch |
| 9 | MON/USD | 0.00745 | 26.22 | +0.27% | 0.98x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | EUL/USD | 0.73 | 14.07 | -1.88% | 1.05x | WEAK 7/100 | EXTREME 96/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0888 | 67.11 | +1.02% | 2.42x | 8295 | STRONG 89/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

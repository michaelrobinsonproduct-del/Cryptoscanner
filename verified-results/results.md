# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T18:38:41.572495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46941816610
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2c1c189b23352d86a0225cd68a50f04bb9f95302 (atomic ledger/results publication)
**Ledger generation:** 2764 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.09983 | 77.611 | 72.044 | +7.96% | -1.42% | 2.26x | 20.1 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | PIEVERSE/USD | 2.9719 | 70.948 | 56.877 | +4.71% | -0.19% | 3.50x | 33.4 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026727 | 57.424 | 59.333 | +4.22% | -0.60% | 1.11x | 3.4 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.006516 | 57.405 | 62.923 | +6.51% | -2.19% | 1.54x | 27.7 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | QNT/USD | 144.16 | 55.181 | 43.133 | +0.53% | -0.59% | 156.77x | 3.5 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 182.3743 | 48.023 | 49.199 | +0.41% | -0.51% | 1.14x | 7.0 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00884 | 47.717 | 56.308 | +2.55% | -0.11% | 0.20x | 11.3 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PONS/USD | 0.1203 | 45.889 | 54.612 | +3.98% | -0.58% | 0.42x | 8.3 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07688 | 44.398 | 49.735 | +2.49% | -0.08% | 0.51x | 6.5 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.29118 | 38.014 | 46.658 | +1.01% | -0.00% | 0.14x | 1.0 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3644.4 | 34.480 | 43.592 | +1.54% | +0.04% | 0.07x | 0.3 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | RIVER/USD | 0.7936 | 29.620 | 19.450 | +0.46% | +2.23% | 0.90x | 32.9 | 2026-12-02T18:38:33.982636+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 72.044 | 0.09983 | -1.42% | 2.26x |
| 2 | SPACE/USD | 62.923 | 0.006516 | -2.19% | 1.54x |
| 3 | SENT/USD | 59.333 | 0.026727 | -0.60% | 1.11x |
| 4 | PIEVERSE/USD | 56.877 | 2.9719 | -0.19% | 3.50x |
| 5 | MON/USD | 56.308 | 0.00884 | -0.11% | 0.20x |
| 6 | PONS/USD | 54.612 | 0.1203 | -0.58% | 0.42x |
| 7 | CC/USD | 49.735 | 0.07688 | -0.08% | 0.51x |
| 8 | TAO/USD | 49.199 | 182.3743 | -0.51% | 1.14x |
| 9 | TRX/USD | 46.658 | 0.29118 | -0.00% | 0.14x |
| 10 | XAUT/USD | 43.592 | 3644.4 | +0.04% | 0.07x |
| 11 | QNT/USD | 43.133 | 144.16 | -0.59% | 156.77x |
| 12 | RIVER/USD | 19.450 | 0.7936 | +2.23% | 0.90x |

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

- Persisted scans: 2764; predictions: 25234; observations: 1676129.
- Matured sampled outcomes across 1/6/24/48h: 69518; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 331 (sampled only; not a success-rate estimate).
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

**Writer:** 46941816610 · **Generation:** 2764 · **Legacy run:** 46941816610
**Main quote time:** 2026-12-02T18:38:41.572495+00:00 · **Legacy report time:** 2026-12-02T18:39:56.014607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.09983 | 77.61 | -1.42% | 2.26x | MODERATE 59/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | PIEVERSE/USD | 2.9719 | 70.95 | -0.19% | 3.50x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 3 | SENT/USD | 0.026727 | 57.42 | -0.60% | 1.11x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 4 | SPACE/USD | 0.006516 | 57.40 | -2.19% | 1.54x | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | QNT/USD | 144.16 | 55.18 | -0.59% | 156.77x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 182.3743 | 48.02 | -0.51% | 1.14x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | MON/USD | 0.00884 | 47.72 | -0.11% | 0.20x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PONS/USD | 0.1203 | 45.89 | -0.58% | 0.42x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 9 | CC/USD | 0.07688 | 44.40 | -0.08% | 0.51x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | TRX/USD | 0.29118 | 38.01 | -0.00% | 0.14x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XAUT/USD | 3644.4 | 34.48 | +0.04% | 0.07x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | RIVER/USD | 0.7936 | 29.62 | +2.23% | 0.90x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

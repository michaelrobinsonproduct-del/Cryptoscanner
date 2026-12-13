# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T19:01:07.710226+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49149767630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 13bf04c03222e2509d89c9452cba31be754faf16 (atomic ledger/results publication)
**Ledger generation:** 4032 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.53 | 94.008 | 79.820 | +3.78% | -0.16% | 3.64x | 3.3 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | KAS/USD | 0.02431 | 85.986 | 68.921 | +9.11% | +0.41% | 16.26x | 24.8 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9701 | 78.081 | 71.933 | +4.85% | -0.32% | 1.78x | 5.8 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 23.327 | 63.285 | 69.060 | +4.76% | -0.25% | 0.55x | 9.0 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78882 | 62.690 | 65.104 | +1.50% | -0.12% | 0.82x | 0.8 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5129 | 61.156 | 64.247 | +1.61% | +0.09% | 0.65x | 4.0 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0480336 | 59.795 | 44.912 | +1.00% | -0.02% | 2.68x | 1.4 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1476.74 | 58.000 | 64.202 | +1.32% | -0.15% | 0.46x | 0.1 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 725.56 | 54.048 | 63.864 | +1.62% | -0.20% | 0.12x | 5.0 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.72 | 53.637 | 61.858 | +1.10% | -0.09% | 0.22x | 1.7 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XBT/USD | 47964.6 | 52.317 | 60.311 | +0.76% | -0.22% | 0.31x | 0.0 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.12382 | 51.744 | 47.105 | +0.74% | -0.01% | 1.47x | 1.6 | 2026-12-13T19:01:01.654273+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.820 | 61.53 | -0.16% | 3.64x |
| 2 | UNI/USD | 71.933 | 3.9701 | -0.32% | 1.78x |
| 3 | VVV/USD | 69.060 | 23.327 | -0.25% | 0.55x |
| 4 | KAS/USD | 68.921 | 0.02431 | +0.41% | 16.26x |
| 5 | XRP/USD | 65.104 | 0.78882 | -0.12% | 0.82x |
| 6 | NEAR/USD | 64.247 | 2.5129 | +0.09% | 0.65x |
| 7 | ETH/USD | 64.202 | 1476.74 | -0.15% | 0.46x |
| 8 | ZEC/USD | 63.864 | 725.56 | -0.20% | 0.12x |
| 9 | SOL/USD | 61.858 | 57.72 | -0.09% | 0.22x |
| 10 | XBT/USD | 60.311 | 47964.6 | -0.22% | 0.31x |
| 11 | XLM/USD | 47.105 | 0.12382 | -0.01% | 1.47x |
| 12 | XDG/USD | 44.912 | 0.0480336 | -0.02% | 2.68x |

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

- Persisted scans: 4032; predictions: 38612; observations: 2439620.
- Matured sampled outcomes across 1/6/24/48h: 113623; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 967 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49149767630 · **Generation:** 4032 · **Legacy run:** 49149767630
**Main quote time:** 2026-12-13T19:01:07.710226+00:00 · **Legacy report time:** 2026-12-13T19:02:02.632445+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.53 | 94.01 | -0.16% | 3.64x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02431 | 85.99 | +0.41% | 16.26x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | UNI/USD | 3.9701 | 78.08 | -0.32% | 1.78x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 23.327 | 63.28 | -0.25% | 0.55x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | XRP/USD | 0.78882 | 62.69 | -0.12% | 0.82x | WEAK 36/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.5129 | 61.16 | +0.09% | 0.65x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0480336 | 59.79 | -0.02% | 2.68x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1476.74 | 58.00 | -0.15% | 0.46x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ZEC/USD | 725.56 | 54.05 | -0.20% | 0.12x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 57.72 | 53.64 | -0.09% | 0.22x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XBT/USD | 47964.6 | 52.32 | -0.22% | 0.31x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.12382 | 51.74 | -0.01% | 1.47x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02424 | 83.01 | +0.41% | 16.26x | 3722 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD | 0.09505 | 72.20 | +0.39% | 8.08x | 5973 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

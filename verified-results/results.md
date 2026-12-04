# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T18:32:35.328888+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47397848370
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1b435ccbc10d98e374a7ed2361958bf57afadbe3 (atomic ledger/results publication)
**Ledger generation:** 3030 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02572 | 92.565 | 78.709 | +7.17% | +0.51% | 2.13x | 15.6 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 96/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ARB/USD | 0.1234 | 74.633 | 57.649 | +2.83% | +0.66% | 2.37x | 8.1 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.09464 | 71.557 | 55.232 | +0.71% | +0.27% | 4.06x | 9.5 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | MEGA/USD | 0.03823 | 68.783 | 49.948 | +3.80% | +0.77% | 2.52x | 15.7 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XPL/USD | 0.04622 | 56.844 | 38.561 | +1.12% | +0.66% | 5.35x | 4.3 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PAXG/USD | 3734.35 | 55.671 | 53.342 | +0.69% | -0.04% | 1.26x | 1.4 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | WEAK 38/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XAUT/USD | 3737.9 | 55.069 | 49.206 | +0.83% | -0.02% | 1.60x | 0.3 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1373 | 53.816 | 36.600 | +1.70% | +0.44% | 15.11x | 14.6 | 2026-12-04T18:32:31.782828+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 78.709 | 0.02572 | +0.51% | 2.13x |
| 2 | ARB/USD | 57.649 | 0.1234 | +0.66% | 2.37x |
| 3 | ALGO/USD | 55.232 | 0.09464 | +0.27% | 4.06x |
| 4 | PAXG/USD | 53.342 | 3734.35 | -0.04% | 1.26x |
| 5 | MEGA/USD | 49.948 | 0.03823 | +0.77% | 2.52x |
| 6 | XAUT/USD | 49.206 | 3737.9 | -0.02% | 1.60x |
| 7 | XPL/USD | 38.561 | 0.04622 | +0.66% | 5.35x |
| 8 | WIF/USD | 36.600 | 0.1373 | +0.44% | 15.11x |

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

- Persisted scans: 3030; predictions: 27583; observations: 1837760.
- Matured sampled outcomes across 1/6/24/48h: 76035; gap abstentions: 30306. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47397848370 · **Generation:** 3030 · **Legacy run:** 47397848370
**Main quote time:** 2026-12-04T18:32:35.328888+00:00 · **Legacy report time:** 2026-12-04T18:33:08.138814+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02572 | 92.57 | +0.51% | 2.13x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1234 | 74.63 | +0.66% | 2.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09464 | 71.56 | +0.27% | 4.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | MEGA/USD ⭐ | 0.03823 | 68.78 | +0.77% | 2.52x | STRONG 94/100 | VERY_HIGH 73/100 | Watch |
| 5 | XPL/USD ⭐ | 0.04622 | 56.84 | +0.66% | 5.35x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 6 | PAXG/USD | 3734.35 | 55.67 | -0.04% | 1.26x | WEAK 38/100 | HIGH 61/100 | Watch |
| 7 | XAUT/USD | 3737.9 | 55.07 | -0.02% | 1.60x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 8 | WIF/USD ⭐ | 0.1373 | 53.82 | +0.44% | 15.11x | STRONG 87/100 | HIGH 66/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02572 | 82.95 | +0.51% | 2.13x | 7966 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1233 | 69.57 | +0.66% | 2.37x | 3071 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | MEGA/USD ⭐ | 0.03823 | 65.64 | +0.77% | 2.52x | 1312 | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 4 | XPL/USD ⭐ | 0.04636 | 57.15 | +0.66% | 5.35x | 5466 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 5 | ALGO/USD ⭐ | 0.09457 | 53.46 | +0.27% | 4.06x | 31826 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 6 | WIF/USD ⭐ | 0.1374 | 49.26 | +0.44% | 15.11x | 2090 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 7 | ASTER/USD | 0.40254 | 37.20 | +0.66% | 2.91x | 6439 | MODERATE 69/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XDC/USD, ARB/USD, ALGO/USD, MEGA/USD, XPL/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

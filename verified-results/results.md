# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T00:58:52.407538+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47007118439
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 66454bbd423e198b6d549aa6be70079f1812e834 (atomic ledger/results publication)
**Ledger generation:** 2797 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 59176.6 | 73.612 | 58.686 | +0.53% | -0.01% | 6.34x | 0.0 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.5097 | 63.561 | 52.522 | +3.16% | +3.04% | 0.58x | 6.0 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.04785 | 58.223 | 43.850 | +0.36% | -0.13% | 4.67x | 4.2 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 70.86 | 57.974 | 58.069 | +0.54% | +0.03% | 0.98x | 1.4 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 772.17 | 53.319 | 53.668 | +0.29% | -0.36% | 1.15x | 6.7 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7843 | 52.404 | 44.062 | +1.09% | +0.16% | 1.75x | 1.7 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1655.6 | 51.850 | 59.322 | +0.62% | -0.01% | 0.26x | 0.1 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6608 | 51.449 | 50.347 | +0.40% | +0.02% | 1.10x | 3.0 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.92929 | 50.666 | 56.706 | +0.32% | -0.04% | 0.42x | 1.1 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | OP/USD | 0.07248 | 50.102 | 37.913 | +1.13% | +0.26% | 2.09x | 2.8 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 11 | BNB/USD | 560.43 | 49.555 | 41.189 | +0.35% | +0.10% | 1.79x | 1.6 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TAO/USD | 182.1205 | 43.537 | 47.950 | +0.27% | -0.34% | 0.73x | 7.3 | 2026-12-03T00:58:45.824717+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 59.322 | 1655.6 | -0.01% | 0.26x |
| 2 | XBT/USD | 58.686 | 59176.6 | -0.01% | 6.34x |
| 3 | SOL/USD | 58.069 | 70.86 | +0.03% | 0.98x |
| 4 | XRP/USD | 56.706 | 0.92929 | -0.04% | 0.42x |
| 5 | ZEC/USD | 53.668 | 772.17 | -0.36% | 1.15x |
| 6 | PEARL/USD | 52.522 | 1.5097 | +3.04% | 0.58x |
| 7 | SUI/USD | 50.347 | 0.6608 | +0.02% | 1.10x |
| 8 | TAO/USD | 47.950 | 182.1205 | -0.34% | 0.73x |
| 9 | UNI/USD | 44.062 | 4.7843 | +0.16% | 1.75x |
| 10 | NIGHT/USD | 43.850 | 0.04785 | -0.13% | 4.67x |
| 11 | BNB/USD | 41.189 | 560.43 | +0.10% | 1.79x |
| 12 | OP/USD | 37.913 | 0.07248 | +0.26% | 2.09x |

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

- Persisted scans: 2797; predictions: 25605; observations: 1696259.
- Matured sampled outcomes across 1/6/24/48h: 71199; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47007118439 · **Generation:** 2797 · **Legacy run:** 47007118439
**Main quote time:** 2026-12-03T00:58:52.407538+00:00 · **Legacy report time:** 2026-12-03T00:59:44.597647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59176.6 | 73.61 | -0.01% | 6.34x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | PEARL/USD | 1.5097 | 63.56 | +3.04% | 0.58x | MODERATE 62/100 | EXTREME 85/100 | Do nothing |
| 3 | NIGHT/USD | 0.04785 | 58.22 | -0.13% | 4.67x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 70.86 | 57.97 | +0.03% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 772.17 | 53.32 | -0.36% | 1.15x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD ⭐ | 4.7843 | 52.40 | +0.16% | 1.75x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1655.6 | 51.85 | -0.01% | 0.26x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.6608 | 51.45 | +0.02% | 1.10x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.92929 | 50.67 | -0.04% | 0.42x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | OP/USD | 0.07248 | 50.10 | +0.26% | 2.09x | STRONG 80/100 | HIGH 67/100 | Watch |
| 11 | BNB/USD ⭐ | 560.43 | 49.55 | +0.10% | 1.79x | STRONG 70/100 | HIGH 55/100 | Watch |
| 12 | TAO/USD | 182.1205 | 43.54 | -0.34% | 0.73x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 142.58 | 51.89 | +0.36% | 3.30x | 6790 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | BNB/USD ⭐ | 560.76 | 48.22 | +0.10% | 1.79x | 3539 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD ⭐ | 4.7938 | 47.84 | +0.16% | 1.75x | 4191 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

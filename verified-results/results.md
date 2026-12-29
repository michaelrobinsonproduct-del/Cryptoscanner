# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:02:42.232303+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52468894005
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cf928f4667742cfad6f8170ec02e377a14120ecf (atomic ledger/results publication)
**Ledger generation:** 5769 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.932 | 85.905 | 72.653 | +3.31% | +0.72% | 1.96x | 11.1 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.2259 | 76.973 | 59.002 | +0.89% | +0.59% | 2.59x | 4.5 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZAMA/USD | 0.02983 | 65.705 | 50.873 | +3.08% | -0.03% | 11.48x | 3.4 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10887 | 58.064 | 52.973 | +2.12% | -0.73% | 1.88x | 13.8 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LINK/USD | 7.64083 | 54.337 | 48.543 | +0.79% | -0.33% | 1.75x | 3.4 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 177.9422 | 54.298 | 54.161 | +0.41% | -0.11% | 1.07x | 7.4 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.56 | 51.958 | 56.669 | +0.72% | +0.00% | 0.53x | 1.8 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 819.7 | 50.691 | 54.848 | +0.33% | -0.19% | 0.68x | 4.9 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SHIB/USD | 3.097e-06 | 46.544 | 32.830 | +0.52% | -0.26% | 2.85x | 6.5 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRX/USD | 0.286083 | 45.346 | 45.140 | +0.63% | +0.02% | 1.01x | 1.6 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04607 | 43.961 | 48.789 | +1.39% | -0.37% | 0.70x | 4.3 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003223 | 32.832 | 41.382 | +1.64% | +0.03% | 0.13x | 6.2 | 2026-12-29T07:02:33.629351+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.653 | 37.932 | +0.72% | 1.96x |
| 2 | NEAR/USD | 59.002 | 2.2259 | +0.59% | 2.59x |
| 3 | SUI/USD | 56.669 | 0.56 | +0.00% | 0.53x |
| 4 | ZEC/USD | 54.848 | 819.7 | -0.19% | 0.68x |
| 5 | TAO/USD | 54.161 | 177.9422 | -0.11% | 1.07x |
| 6 | ALGO/USD | 52.973 | 0.10887 | -0.73% | 1.88x |
| 7 | ZAMA/USD | 50.873 | 0.02983 | -0.03% | 11.48x |
| 8 | HBAR/USD | 48.789 | 0.04607 | -0.37% | 0.70x |
| 9 | LINK/USD | 48.543 | 7.64083 | -0.33% | 1.75x |
| 10 | TRX/USD | 45.140 | 0.286083 | +0.02% | 1.01x |
| 11 | PENGU/USD | 41.382 | 0.003223 | +0.03% | 0.13x |
| 12 | SHIB/USD | 32.830 | 3.097e-06 | -0.26% | 2.85x |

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

- Persisted scans: 5769; predictions: 55337; observations: 3483865.
- Matured sampled outcomes across 1/6/24/48h: 168501; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52468894005 · **Generation:** 5769 · **Legacy run:** 52468894005
**Main quote time:** 2026-12-29T07:02:42.232303+00:00 · **Legacy report time:** 2026-12-29T07:03:09.350364+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.932 | 85.91 | +0.72% | 1.96x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2259 | 76.97 | +0.59% | 2.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZAMA/USD | 0.02983 | 65.70 | -0.03% | 11.48x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 4 | ALGO/USD | 0.10887 | 58.06 | -0.73% | 1.88x | WEAK 44/100 | HIGH 67/100 | Watch |
| 5 | LINK/USD | 7.64083 | 54.34 | -0.33% | 1.75x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 177.9422 | 54.30 | -0.11% | 1.07x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.56 | 51.96 | +0.00% | 0.53x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 819.7 | 50.69 | -0.19% | 0.68x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SHIB/USD | 3.097e-06 | 46.54 | -0.26% | 2.85x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 10 | TRX/USD | 0.286083 | 45.35 | +0.02% | 1.01x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | HBAR/USD | 0.04607 | 43.96 | -0.37% | 0.70x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PENGU/USD | 0.003223 | 32.83 | +0.03% | 0.13x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.932 | 82.77 | +0.72% | 1.96x | 14851 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2256 | 65.31 | +0.59% | 2.59x | 12341 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

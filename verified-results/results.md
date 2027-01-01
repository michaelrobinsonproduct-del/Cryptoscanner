# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T22:16:23.385468+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53207173659
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c6fa66b238a21f1ac907040e614581880fafa69d (atomic ledger/results publication)
**Ledger generation:** 6190 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.941 | 81.567 | 93.161 | +6.34% | -1.17% | 0.43x | 12.5 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | DRIFT/USD | 0.006339 | 74.649 | 68.837 | +5.99% | -0.11% | 1.64x | 7.9 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | QNT/USD | 120.45 | 74.545 | 90.606 | +5.41% | -2.87% | 0.83x | 0.8 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | DGAI/USD | 0.7602 | 70.558 | 68.922 | +4.22% | +0.51% | 0.91x | 10.7 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5778 | 67.984 | 76.789 | +3.22% | -0.87% | 0.55x | 1.6 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 71 | 58.110 | 63.794 | +1.46% | -0.63% | 0.75x | 2.8 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ENA/USD | 0.1244 | 38.355 | 50.004 | +1.80% | -1.03% | 0.35x | 16.1 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 19/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04132 | 35.576 | 47.551 | +1.85% | -0.91% | 0.26x | 2.4 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | GRASS/USD | 0.3409 | 30.949 | 35.224 | +1.55% | -0.53% | 0.84x | 14.7 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00878 | 29.144 | 38.901 | +1.39% | +0.00% | 0.02x | 11.4 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | USELESS/USD | 0.09784 | 28.739 | 37.523 | +0.75% | -1.06% | 0.65x | 16.4 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 14/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | ONDO/USD | 0.13546 | 24.545 | 32.788 | +0.83% | -0.40% | 0.38x | 14.0 | 2027-01-01T22:16:15.412544+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.161 | 36.941 | -1.17% | 0.43x |
| 2 | QNT/USD | 90.606 | 120.45 | -2.87% | 0.83x |
| 3 | NEAR/USD | 76.789 | 2.5778 | -0.87% | 0.55x |
| 4 | DGAI/USD | 68.922 | 0.7602 | +0.51% | 0.91x |
| 5 | DRIFT/USD | 68.837 | 0.006339 | -0.11% | 1.64x |
| 6 | HYPE/USD | 63.794 | 71 | -0.63% | 0.75x |
| 7 | ENA/USD | 50.004 | 0.1244 | -1.03% | 0.35x |
| 8 | NIGHT/USD | 47.551 | 0.04132 | -0.91% | 0.26x |
| 9 | MON/USD | 38.901 | 0.00878 | +0.00% | 0.02x |
| 10 | USELESS/USD | 37.523 | 0.09784 | -1.06% | 0.65x |
| 11 | GRASS/USD | 35.224 | 0.3409 | -0.53% | 0.84x |
| 12 | ONDO/USD | 32.788 | 0.13546 | -0.40% | 0.38x |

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

- Persisted scans: 6190; predictions: 60171; observations: 3738579.
- Matured sampled outcomes across 1/6/24/48h: 187360; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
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

**Writer:** 53207173659 · **Generation:** 6190 · **Legacy run:** 53207173659
**Main quote time:** 2027-01-01T22:16:23.385468+00:00 · **Legacy report time:** 2027-01-01T22:16:58.897588+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.941 | 81.57 | -1.17% | 0.43x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 2 | DRIFT/USD | 0.006339 | 74.65 | -0.11% | 1.64x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 3 | QNT/USD | 120.45 | 74.54 | -2.87% | 0.83x | WEAK 42/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | DGAI/USD | 0.7602 | 70.56 | +0.51% | 0.91x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | NEAR/USD | 2.5778 | 67.98 | -0.87% | 0.55x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 71 | 58.11 | -0.63% | 0.75x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ENA/USD | 0.1244 | 38.36 | -1.03% | 0.35x | WEAK 19/100 | EXTREME 86/100 | Do nothing |
| 8 | NIGHT/USD | 0.04132 | 35.58 | -0.91% | 0.26x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | GRASS/USD | 0.3409 | 30.95 | -0.53% | 0.84x | WEAK 15/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | MON/USD | 0.00878 | 29.14 | +0.00% | 0.02x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | USELESS/USD | 0.09784 | 28.74 | -1.06% | 0.65x | WEAK 14/100 | EXTREME 86/100 | Do nothing |
| 12 | ONDO/USD | 0.13546 | 24.55 | -0.40% | 0.38x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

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

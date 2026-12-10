# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T07:52:06.099402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48498255774
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c51b5036560f714a5d349bdd4ff6e4245ee98fe (atomic ledger/results publication)
**Ledger generation:** 3649 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0913 | 99.101 | 70.024 | +5.06% | +2.82% | 12.86x | 22.0 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 153.3299 | 85.911 | 68.878 | +2.13% | +0.53% | 2.44x | 2.1 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.8262 | 75.772 | 56.354 | +0.60% | +1.09% | 2.40x | 5.7 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 25.451 | 63.898 | 63.040 | +2.40% | +0.52% | 0.83x | 8.7 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5535 | 63.625 | 67.526 | +2.79% | +0.27% | 0.47x | 1.8 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ADA/USD | 0.13126 | 62.631 | 54.504 | +0.43% | +0.37% | 1.63x | 7.0 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AAVE/USD | 93.54 | 56.348 | 53.868 | +0.95% | -0.03% | 1.26x | 6.4 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | WEAK 38/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07931 | 55.211 | 55.201 | +3.13% | +0.11% | 0.94x | 15.1 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 36.23 | 53.259 | 58.673 | +0.92% | +0.28% | 0.32x | 5.5 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 798.8 | 52.759 | 56.536 | +0.51% | +0.52% | 0.36x | 4.1 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9476 | 44.151 | 39.731 | +0.29% | -0.10% | 1.49x | 6.1 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.049 | 32.932 | 40.673 | +0.35% | -0.04% | 0.25x | 2.0 | 2026-12-10T07:51:57.330983+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FET/USD | 70.024 | 0.0913 | +2.82% | 12.86x |
| 2 | TAO/USD | 68.878 | 153.3299 | +0.53% | 2.44x |
| 3 | DOT/USD | 67.526 | 0.5535 | +0.27% | 0.47x |
| 4 | VVV/USD | 63.040 | 25.451 | +0.52% | 0.83x |
| 5 | LTC/USD | 58.673 | 36.23 | +0.28% | 0.32x |
| 6 | ZEC/USD | 56.536 | 798.8 | +0.52% | 0.36x |
| 7 | NEAR/USD | 56.354 | 2.8262 | +1.09% | 2.40x |
| 8 | TRUST/USD | 55.201 | 0.07931 | +0.11% | 0.94x |
| 9 | ADA/USD | 54.504 | 0.13126 | +0.37% | 1.63x |
| 10 | AAVE/USD | 53.868 | 93.54 | -0.03% | 1.26x |
| 11 | HBAR/USD | 40.673 | 0.049 | -0.04% | 0.25x |
| 12 | UNI/USD | 39.731 | 3.9476 | -0.10% | 1.49x |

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

- Persisted scans: 3649; predictions: 34337; observations: 2210668.
- Matured sampled outcomes across 1/6/24/48h: 96635; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48498255774 · **Generation:** 3649 · **Legacy run:** 48498255774
**Main quote time:** 2026-12-10T07:52:06.099402+00:00 · **Legacy report time:** 2026-12-10T07:52:44.714531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0913 | 99.10 | +2.82% | 12.86x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 153.3299 | 85.91 | +0.53% | 2.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.8262 | 75.77 | +1.09% | 2.40x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD | 25.451 | 63.90 | +0.52% | 0.83x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | DOT/USD | 0.5535 | 63.62 | +0.27% | 0.47x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | ADA/USD | 0.13126 | 62.63 | +0.37% | 1.63x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | AAVE/USD | 93.54 | 56.35 | -0.03% | 1.26x | WEAK 38/100 | HIGH 61/100 | Watch |
| 8 | TRUST/USD | 0.07931 | 55.21 | +0.11% | 0.94x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 36.23 | 53.26 | +0.28% | 0.32x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 798.8 | 52.76 | +0.52% | 0.36x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | UNI/USD | 3.9476 | 44.15 | -0.10% | 1.49x | WEAK 42/100 | HIGH 61/100 | Watch |
| 12 | HBAR/USD | 0.049 | 32.93 | -0.04% | 0.25x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0915 | 95.39 | +2.82% | 12.86x | 7530 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 153.3204 | 69.89 | +0.53% | 2.44x | 9718 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD | 0.05941 | 61.07 | +0.44% | 2.75x | 2059 | STRONG 86/100 | HIGH 60/100 | Watch |

**Same-run overlap:** FET/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

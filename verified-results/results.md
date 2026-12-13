# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T04:21:50.119281+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49065596083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 336906e17d92cad223133879e22c1ec4777c4ccf (atomic ledger/results publication)
**Ledger generation:** 3969 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 57.69 | 77.097 | 61.490 | +1.05% | +0.12% | 2.99x | 1.7 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 39.94 | 71.257 | 55.505 | +0.25% | +0.15% | 2.57x | 2.5 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4881 | 67.872 | 54.389 | +0.60% | +0.19% | 2.25x | 2.8 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 720.4 | 64.943 | 58.994 | +0.90% | -0.00% | 1.60x | 4.6 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78346 | 62.849 | 60.273 | +0.81% | +0.17% | 1.17x | 0.8 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.123829 | 57.567 | 41.872 | +0.31% | +0.14% | 13.27x | 4.5 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 47914.2 | 56.763 | 59.570 | +0.65% | +0.05% | 0.70x | 0.0 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 60.41 | 56.587 | 63.862 | +1.89% | +0.12% | 0.21x | 3.3 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1470.63 | 54.723 | 61.267 | +0.90% | +0.04% | 0.33x | 0.1 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 452.67 | 53.663 | 38.486 | +0.65% | +0.04% | 4.34x | 2.9 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 11 | DOT/USD | 0.546 | 50.760 | 41.171 | +1.47% | -0.24% | 2.08x | 1.8 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9068 | 47.669 | 57.618 | +3.18% | -0.37% | 0.19x | 6.9 | 2026-12-13T04:21:41.317285+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 63.862 | 60.41 | +0.12% | 0.21x |
| 2 | SOL/USD | 61.490 | 57.69 | +0.12% | 2.99x |
| 3 | ETH/USD | 61.267 | 1470.63 | +0.04% | 0.33x |
| 4 | XRP/USD | 60.273 | 0.78346 | +0.17% | 1.17x |
| 5 | XBT/USD | 59.570 | 47914.2 | +0.05% | 0.70x |
| 6 | ZEC/USD | 58.994 | 720.4 | -0.00% | 1.60x |
| 7 | UNI/USD | 57.618 | 3.9068 | -0.37% | 0.19x |
| 8 | LTC/USD | 55.505 | 39.94 | +0.15% | 2.57x |
| 9 | NEAR/USD | 54.389 | 2.4881 | +0.19% | 2.25x |
| 10 | ADA/USD | 41.872 | 0.123829 | +0.14% | 13.27x |
| 11 | DOT/USD | 41.171 | 0.546 | -0.24% | 2.08x |
| 12 | BNB/USD | 38.486 | 452.67 | +0.04% | 4.34x |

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

- Persisted scans: 3969; predictions: 37856; observations: 2401694.
- Matured sampled outcomes across 1/6/24/48h: 110575; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 896 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49065596083 · **Generation:** 3969 · **Legacy run:** 49065596083
**Main quote time:** 2026-12-13T04:21:50.119281+00:00 · **Legacy report time:** 2026-12-13T04:22:30.327625+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.69 | 77.10 | +0.12% | 2.99x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD | 39.94 | 71.26 | +0.15% | 2.57x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.4881 | 67.87 | +0.19% | 2.25x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 720.4 | 64.94 | -0.00% | 1.60x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78346 | 62.85 | +0.17% | 1.17x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.123829 | 57.57 | +0.14% | 13.27x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 47914.2 | 56.76 | +0.05% | 0.70x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 60.41 | 56.59 | +0.12% | 0.21x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1470.63 | 54.72 | +0.04% | 0.33x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 452.67 | 53.66 | +0.04% | 4.34x | STRONG 72/100 | HIGH 60/100 | Watch |
| 11 | DOT/USD | 0.546 | 50.76 | -0.24% | 2.08x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 12 | UNI/USD | 3.9068 | 47.67 | -0.37% | 0.19x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.69 | 69.48 | +0.12% | 2.99x | 24410 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 22.909 | 66.61 | +1.08% | 1.80x | 3316 | STRONG 78/100 | HIGH 60/100 | Watch |
| 3 | XRP/USD ⭐ | 0.78358 | 61.29 | +0.17% | 1.17x | 14545 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | FUN/USD | 0.01014 | 55.04 | +0.59% | 1.37x | 2213 | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | XDG/USD | 0.048073 | 54.93 | +0.16% | 1.08x | 3126 | MODERATE 52/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T22:05:34.400700+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47433879614
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 420fd9cea4b5024723f6b1ce42f75d1f888f26ff (atomic ledger/results publication)
**Ledger generation:** 3048 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02533 | 84.430 | 69.316 | +5.54% | +0.88% | 2.07x | 19.8 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XAUT/USD | 3769.6 | 69.010 | 53.592 | +1.68% | +0.18% | 2.45x | 0.3 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PAXG/USD | 3770.07 | 60.313 | 65.748 | +1.65% | +0.18% | 0.37x | 1.7 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 952.05 | 54.690 | 52.040 | +0.93% | +1.12% | 0.70x | 18.9 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09422 | 48.793 | 50.492 | +0.27% | +0.57% | 0.55x | 12.7 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02074 | 39.244 | 35.785 | +3.54% | +1.18% | 0.76x | 43.8 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | WEAK 35/100 | EXTREME 89/100 | Do nothing | WATCH |
| 7 | MEGA/USD | 0.03714 | 24.921 | 23.572 | +0.84% | -0.16% | 1.22x | 27.0 | 2026-12-04T22:05:31.730690+00:00 | Not calibrated | WEAK 12/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 69.316 | 0.02533 | +0.88% | 2.07x |
| 2 | PAXG/USD | 65.748 | 3770.07 | +0.18% | 0.37x |
| 3 | XAUT/USD | 53.592 | 3769.6 | +0.18% | 2.45x |
| 4 | ZEC/USD | 52.040 | 952.05 | +1.12% | 0.70x |
| 5 | ALGO/USD | 50.492 | 0.09422 | +0.57% | 0.55x |
| 6 | FIGHT/USD | 35.785 | 0.02074 | +1.18% | 0.76x |
| 7 | MEGA/USD | 23.572 | 0.03714 | -0.16% | 1.22x |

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

- Persisted scans: 3048; predictions: 27711; observations: 1848593.
- Matured sampled outcomes across 1/6/24/48h: 76554; gap abstentions: 30546. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47433879614 · **Generation:** 3048 · **Legacy run:** 47433879614
**Main quote time:** 2026-12-04T22:05:34.400700+00:00 · **Legacy report time:** 2026-12-04T22:05:55.061350+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02533 | 84.43 | +0.88% | 2.07x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3769.6 | 69.01 | +0.18% | 2.45x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | PAXG/USD | 3770.07 | 60.31 | +0.18% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 952.05 | 54.69 | +1.12% | 0.70x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | ALGO/USD | 0.09422 | 48.79 | +0.57% | 0.55x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | FIGHT/USD | 0.02074 | 39.24 | +1.18% | 0.76x | WEAK 35/100 | EXTREME 89/100 | Do nothing |
| 7 | MEGA/USD | 0.03714 | 24.92 | -0.16% | 1.22x | WEAK 12/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02528 | 83.16 | +0.88% | 2.07x | 7667 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3769.8 | 67.07 | +0.18% | 2.45x | 4738 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDC/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

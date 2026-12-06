# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T22:22:35.008007+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47709385654
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 63004c415b016c1dce341ed2c6a03c2b705ce84f (atomic ledger/results publication)
**Ledger generation:** 3304 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 61.3 | 112.882 | 99.184 | +8.40% | -0.26% | 3.10x | 1.6 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1436.71 | 112.044 | 99.965 | +8.20% | -0.06% | 2.24x | 0.1 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0255 | 109.517 | 93.895 | +7.50% | +0.12% | 4.38x | 3.2 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 34.31 | 108.983 | 97.027 | +6.42% | -0.61% | 5.83x | 5.8 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 46256.1 | 107.509 | 99.924 | +7.50% | -0.32% | 1.92x | 0.2 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 120.37 | 103.443 | 95.907 | +7.70% | -0.80% | 2.15x | 4.2 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | INJ/USD | 5.305 | 102.902 | 98.115 | +8.73% | +0.46% | 1.25x | 3.8 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77044 | 96.763 | 85.838 | +4.53% | -0.09% | 2.14x | 1.7 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0489398 | 94.421 | 99.949 | +10.00% | -0.15% | 0.52x | 0.1 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04527 | 94.116 | 78.672 | +4.94% | +0.09% | 4.14x | 2.2 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ADA/USD | 0.127995 | 90.350 | 85.812 | +4.86% | -0.23% | 1.57x | 6.5 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TAO/USD | 155.973 | 90.215 | 97.236 | +8.22% | -0.29% | 0.44x | 5.5 | 2026-12-06T22:22:26.640200+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.965 | 1436.71 | -0.06% | 2.24x |
| 2 | XDG/USD | 99.949 | 0.0489398 | -0.15% | 0.52x |
| 3 | XBT/USD | 99.924 | 46256.1 | -0.32% | 1.92x |
| 4 | SOL/USD | 99.184 | 61.3 | -0.26% | 3.10x |
| 5 | INJ/USD | 98.115 | 5.305 | +0.46% | 1.25x |
| 6 | TAO/USD | 97.236 | 155.973 | -0.29% | 0.44x |
| 7 | LTC/USD | 97.027 | 34.31 | -0.61% | 5.83x |
| 8 | QNT/USD | 95.907 | 120.37 | -0.80% | 2.15x |
| 9 | UNI/USD | 93.895 | 4.0255 | +0.12% | 4.38x |
| 10 | XRP/USD | 85.838 | 0.77044 | -0.09% | 2.14x |
| 11 | ADA/USD | 85.812 | 0.127995 | -0.23% | 1.57x |
| 12 | NIGHT/USD | 78.672 | 0.04527 | +0.09% | 4.14x |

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

- Persisted scans: 3304; predictions: 30609; observations: 2003897.
- Matured sampled outcomes across 1/6/24/48h: 86206; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 587 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47709385654 · **Generation:** 3304 · **Legacy run:** 47709385654
**Main quote time:** 2026-12-06T22:22:35.008007+00:00 · **Legacy report time:** 2026-12-06T22:23:03.479956+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 61.3 | 112.88 | -0.26% | 3.10x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1436.71 | 112.04 | -0.06% | 2.24x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD ⭐ | 4.0255 | 109.52 | +0.12% | 4.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD | 34.31 | 108.98 | -0.61% | 5.83x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 46256.1 | 107.51 | -0.32% | 1.92x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD | 120.37 | 103.44 | -0.80% | 2.15x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | INJ/USD ⭐ | 5.305 | 102.90 | +0.46% | 1.25x | STRONG 95/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.77044 | 96.76 | -0.09% | 2.14x | STRONG 78/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0489398 | 94.42 | -0.15% | 0.52x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | NIGHT/USD ⭐ | 0.04527 | 94.12 | +0.09% | 4.14x | STRONG 100/100 | HIGH 55/100 | Watch |
| 11 | ADA/USD | 0.127995 | 90.35 | -0.23% | 1.57x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | TAO/USD | 155.973 | 90.22 | -0.29% | 0.44x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0255 | 98.23 | +0.12% | 4.38x | 11359 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04527 | 97.97 | +0.09% | 4.14x | 25594 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | INJ/USD ⭐ | 5.305 | 91.06 | +0.46% | 1.25x | 17591 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, INJ/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

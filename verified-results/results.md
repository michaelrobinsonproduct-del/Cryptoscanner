# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T03:05:40.107979+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47600956130
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** abd22e851afc9921644ac81864387247bbc700d2 (atomic ledger/results publication)
**Ledger generation:** 3192 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1371.87 | 80.997 | 76.946 | +3.31% | +0.08% | 1.37x | 2.5 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 58.85 | 80.942 | 81.771 | +4.07% | -1.36% | 1.60x | 3.4 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | XBT/USD | 43657.6 | 76.243 | 65.234 | +1.46% | -0.43% | 2.32x | 0.0 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.21 | 64.759 | 70.981 | +2.52% | -0.51% | 0.63x | 3.3 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | BNB/USD | 435.04 | 64.012 | 67.020 | +2.42% | -0.15% | 0.77x | 3.2 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 32.77 | 62.619 | 63.454 | +1.64% | -0.03% | 0.93x | 6.1 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRX/USD | 0.256516 | 60.421 | 57.916 | +0.70% | +0.15% | 1.17x | 1.8 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0450047 | 59.574 | 61.509 | +1.16% | -0.25% | 0.93x | 3.2 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TAO/USD | 146.2723 | 53.914 | 61.588 | +1.49% | -0.39% | 0.43x | 7.7 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.7934 | 53.121 | 60.921 | +1.30% | -0.39% | 0.42x | 6.3 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AERO/USD | 0.3153 | 53.057 | 39.954 | +1.12% | -0.38% | 3.20x | 6.3 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 12 | LINK/USD | 7.36378 | 51.858 | 60.863 | +1.27% | -0.47% | 0.33x | 6.1 | 2026-12-06T03:05:31.744806+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 81.771 | 58.85 | -1.36% | 1.60x |
| 2 | ETH/USD | 76.946 | 1371.87 | +0.08% | 1.37x |
| 3 | HYPE/USD | 70.981 | 60.21 | -0.51% | 0.63x |
| 4 | BNB/USD | 67.020 | 435.04 | -0.15% | 0.77x |
| 5 | XBT/USD | 65.234 | 43657.6 | -0.43% | 2.32x |
| 6 | LTC/USD | 63.454 | 32.77 | -0.03% | 0.93x |
| 7 | TAO/USD | 61.588 | 146.2723 | -0.39% | 0.43x |
| 8 | XDG/USD | 61.509 | 0.0450047 | -0.25% | 0.93x |
| 9 | UNI/USD | 60.921 | 3.7934 | -0.39% | 0.42x |
| 10 | LINK/USD | 60.863 | 7.36378 | -0.47% | 0.33x |
| 11 | TRX/USD | 57.916 | 0.256516 | +0.15% | 1.17x |
| 12 | AERO/USD | 39.954 | 0.3153 | -0.38% | 3.20x |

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

- Persisted scans: 3192; predictions: 29265; observations: 1935890.
- Matured sampled outcomes across 1/6/24/48h: 81801; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 465 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47600956130 · **Generation:** 3192 · **Legacy run:** 47600956130
**Main quote time:** 2026-12-06T03:05:40.107979+00:00 · **Legacy report time:** 2026-12-06T03:06:10.245168+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1371.87 | 81.00 | +0.08% | 1.37x | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD | 58.85 | 80.94 | -1.36% | 1.60x | MODERATE 60/100 | HIGH 65/100 | Do nothing |
| 3 | XBT/USD | 43657.6 | 76.24 | -0.43% | 2.32x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 60.21 | 64.76 | -0.51% | 0.63x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | BNB/USD | 435.04 | 64.01 | -0.15% | 0.77x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD | 32.77 | 62.62 | -0.03% | 0.93x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | TRX/USD | 0.256516 | 60.42 | +0.15% | 1.17x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0450047 | 59.57 | -0.25% | 0.93x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | TAO/USD | 146.2723 | 53.91 | -0.39% | 0.43x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 3.7934 | 53.12 | -0.39% | 0.42x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AERO/USD | 0.3153 | 53.06 | -0.38% | 3.20x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 12 | LINK/USD | 7.36378 | 51.86 | -0.47% | 0.33x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1374.16 | 95.37 | +0.08% | 1.37x | 99016 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

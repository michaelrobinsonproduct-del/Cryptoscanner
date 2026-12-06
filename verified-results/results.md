# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T22:02:32.392377+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47707259355
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0aa70dde366b19e29f5a3d2c331d29797e07d5f9 (atomic ledger/results publication)
**Ledger generation:** 3302 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.274 | 109.611 | 96.214 | +8.10% | -0.32% | 3.49x | 7.6 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 120.85 | 109.319 | 93.246 | +8.13% | +0.21% | 3.25x | 9.1 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 155.9079 | 108.230 | 95.334 | +8.17% | -0.42% | 3.61x | 9.3 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1431.69 | 107.696 | 99.127 | +7.82% | -0.11% | 1.91x | 1.7 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487686 | 106.452 | 99.088 | +9.62% | -0.45% | 1.96x | 1.8 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 61.24 | 100.938 | 99.183 | +8.29% | -0.50% | 1.43x | 1.6 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 85.04 | 98.727 | 83.376 | +11.50% | +0.07% | 4.40x | 8.2 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 34.48 | 96.367 | 97.100 | +6.95% | -0.23% | 1.04x | 5.8 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 46230 | 95.723 | 98.518 | +7.44% | -0.13% | 0.79x | 3.0 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.76847 | 93.905 | 84.096 | +4.26% | -0.28% | 2.12x | 1.4 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 62.97 | 93.180 | 98.412 | +7.22% | +0.30% | 0.33x | 3.2 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0114 | 87.459 | 92.945 | +7.12% | -0.09% | 0.50x | 5.0 | 2026-12-06T22:02:26.089392+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 99.183 | 61.24 | -0.50% | 1.43x |
| 2 | ETH/USD | 99.127 | 1431.69 | -0.11% | 1.91x |
| 3 | XDG/USD | 99.088 | 0.0487686 | -0.45% | 1.96x |
| 4 | XBT/USD | 98.518 | 46230 | -0.13% | 0.79x |
| 5 | HYPE/USD | 98.412 | 62.97 | +0.30% | 0.33x |
| 6 | LTC/USD | 97.100 | 34.48 | -0.23% | 1.04x |
| 7 | INJ/USD | 96.214 | 5.274 | -0.32% | 3.49x |
| 8 | TAO/USD | 95.334 | 155.9079 | -0.42% | 3.61x |
| 9 | QNT/USD | 93.246 | 120.85 | +0.21% | 3.25x |
| 10 | UNI/USD | 92.945 | 4.0114 | -0.09% | 0.50x |
| 11 | XRP/USD | 84.096 | 0.76847 | -0.28% | 2.12x |
| 12 | AAVE/USD | 83.376 | 85.04 | +0.07% | 4.40x |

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

- Persisted scans: 3302; predictions: 30585; observations: 2002681.
- Matured sampled outcomes across 1/6/24/48h: 86129; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 586 (sampled only; not a success-rate estimate).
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

**Writer:** 47707259355 · **Generation:** 3302 · **Legacy run:** 47707259355
**Main quote time:** 2026-12-06T22:02:32.392377+00:00 · **Legacy report time:** 2026-12-06T22:03:09.498660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.274 | 109.61 | -0.32% | 3.49x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD ⭐ | 120.85 | 109.32 | +0.21% | 3.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 155.9079 | 108.23 | -0.42% | 3.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1431.69 | 107.70 | -0.11% | 1.91x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0487686 | 106.45 | -0.45% | 1.96x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 61.24 | 100.94 | -0.50% | 1.43x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD | 85.04 | 98.73 | +0.07% | 4.40x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 34.48 | 96.37 | -0.23% | 1.04x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 46230 | 95.72 | -0.13% | 0.79x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.76847 | 93.90 | -0.28% | 2.12x | STRONG 77/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 62.97 | 93.18 | +0.30% | 0.33x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.0114 | 87.46 | -0.09% | 0.50x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04506 | 98.28 | +0.20% | 3.22x | 25695 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | QNT/USD ⭐ | 120.85 | 92.46 | +0.21% | 3.25x | 10497 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T18:19:51.995668+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48613845386
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea137e8354be603b0b1c59ed8ca92045d11b2f51 (atomic ledger/results publication)
**Ledger generation:** 3705 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.298 | 77.260 | 63.057 | +5.23% | +0.61% | 2.12x | 16.8 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | STRONG 89/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.098721 | 74.126 | 83.418 | +6.00% | -0.44% | 0.29x | 3.4 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.159 | 70.514 | 73.704 | +10.96% | +0.00% | 0.68x | 6.3 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04495 | 67.583 | 61.253 | +4.34% | -0.65% | 1.96x | 24.6 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XPL/USD | 0.025 | 64.242 | 35.596 | +1.75% | +4.97% | 1.38x | 20.0 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | APE/USD | 0.05081 | 60.862 | 54.203 | +4.46% | -1.67% | 2.79x | 19.7 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 4.4056 | 59.083 | 36.075 | +1.67% | +1.60% | 22.52x | 16.5 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09656 | 55.057 | 58.944 | +2.65% | +0.47% | 0.38x | 14.5 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FET/USD | 0.0903 | 52.047 | 59.588 | +3.91% | +0.11% | 0.19x | 22.2 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | JTO/USD | 0.1611 | 50.776 | 55.506 | +4.88% | +0.51% | 0.27x | 19.2 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 93.46 | 50.494 | 47.244 | +0.86% | +0.18% | 1.23x | 5.3 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.4587 | 40.164 | 36.771 | +1.40% | -0.16% | 1.42x | 11.7 | 2026-12-10T18:19:43.669714+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 83.418 | 0.098721 | -0.44% | 0.29x |
| 2 | XTEN/USD | 73.704 | 0.159 | +0.00% | 0.68x |
| 3 | GRASS/USD | 63.057 | 0.298 | +0.61% | 2.12x |
| 4 | STRK/USD | 61.253 | 0.04495 | -0.65% | 1.96x |
| 5 | FET/USD | 59.588 | 0.0903 | +0.11% | 0.19x |
| 6 | ALGO/USD | 58.944 | 0.09656 | +0.47% | 0.38x |
| 7 | JTO/USD | 55.506 | 0.1611 | +0.51% | 0.27x |
| 8 | APE/USD | 54.203 | 0.05081 | -1.67% | 2.79x |
| 9 | AAVE/USD | 47.244 | 93.46 | +0.18% | 1.23x |
| 10 | PEARL/USD | 36.771 | 1.4587 | -0.16% | 1.42x |
| 11 | PIEVERSE/USD | 36.075 | 4.4056 | +1.60% | 22.52x |
| 12 | XPL/USD | 35.596 | 0.025 | +4.97% | 1.38x |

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

- Persisted scans: 3705; predictions: 34845; observations: 2243633.
- Matured sampled outcomes across 1/6/24/48h: 98305; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 649 (sampled only; not a success-rate estimate).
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

**Writer:** 48613845386 · **Generation:** 3705 · **Legacy run:** 48613845386
**Main quote time:** 2026-12-10T18:19:51.995668+00:00 · **Legacy report time:** 2026-12-10T18:20:25.902387+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.298 | 77.26 | +0.61% | 2.12x | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 2 | CAP/USD | 0.098721 | 74.13 | -0.44% | 0.29x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | XTEN/USD | 0.159 | 70.51 | +0.00% | 0.68x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 4 | STRK/USD | 0.04495 | 67.58 | -0.65% | 1.96x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 5 | XPL/USD | 0.025 | 64.24 | +4.97% | 1.38x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 6 | APE/USD | 0.05081 | 60.86 | -1.67% | 2.79x | MODERATE 55/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PIEVERSE/USD | 4.4056 | 59.08 | +1.60% | 22.52x | STRONG 80/100 | HIGH 66/100 | Watch |
| 8 | ALGO/USD | 0.09656 | 55.06 | +0.47% | 0.38x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | FET/USD | 0.0903 | 52.05 | +0.11% | 0.19x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 10 | JTO/USD | 0.1611 | 50.78 | +0.51% | 0.27x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 11 | AAVE/USD | 93.46 | 50.49 | +0.18% | 1.23x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | PEARL/USD | 1.4587 | 40.16 | -0.16% | 1.42x | WEAK 35/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.2987 | 77.23 | +1.29% | 3.30x | 1732 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

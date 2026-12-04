# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T18:12:19.753782+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47393817688
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d8399f762a52f63edf00760183fa3a7e8c2cfa5e (atomic ledger/results publication)
**Ledger generation:** 3028 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.0256 | 83.726 | 72.772 | +6.67% | -0.31% | 2.25x | 27.4 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.8308 | 75.150 | 57.993 | +10.40% | +0.43% | 2.76x | 40.4 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | PAXG/USD | 3733.95 | 67.844 | 53.081 | +0.68% | -0.05% | 3.52x | 1.2 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.0951 | 67.239 | 58.684 | +1.20% | -1.18% | 2.45x | 9.5 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 5 | MEGA/USD | 0.038 | 60.615 | 45.483 | +3.18% | +0.03% | 2.51x | 15.8 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02091 | 57.212 | 48.372 | +4.39% | +0.05% | 1.86x | 33.7 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1215 | 55.336 | 42.385 | +1.25% | -0.41% | 3.96x | 16.4 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XAUT/USD | 3738.3 | 52.362 | 49.603 | +0.84% | -0.04% | 1.29x | 0.3 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | WEAK 36/100 | HIGH 61/100 | Watch | WATCH |
| 9 | STABLE/USD | 0.0225 | 40.578 | 44.222 | +3.93% | +0.54% | 0.37x | 31.1 | 2026-12-04T18:12:16.032023+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 72.772 | 0.0256 | -0.31% | 2.25x |
| 2 | ALGO/USD | 58.684 | 0.0951 | -1.18% | 2.45x |
| 3 | PIEVERSE/USD | 57.993 | 2.8308 | +0.43% | 2.76x |
| 4 | PAXG/USD | 53.081 | 3733.95 | -0.05% | 3.52x |
| 5 | XAUT/USD | 49.603 | 3738.3 | -0.04% | 1.29x |
| 6 | FIGHT/USD | 48.372 | 0.02091 | +0.05% | 1.86x |
| 7 | MEGA/USD | 45.483 | 0.038 | +0.03% | 2.51x |
| 8 | STABLE/USD | 44.222 | 0.0225 | +0.54% | 0.37x |
| 9 | ARB/USD | 42.385 | 0.1215 | -0.41% | 3.96x |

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

- Persisted scans: 3028; predictions: 27566; observations: 1836558.
- Matured sampled outcomes across 1/6/24/48h: 75983; gap abstentions: 30294. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47393817688 · **Generation:** 3028 · **Legacy run:** 47393817688
**Main quote time:** 2026-12-04T18:12:19.753782+00:00 · **Legacy report time:** 2026-12-04T18:12:52.179329+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.0256 | 83.73 | -0.31% | 2.25x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.8308 | 75.15 | +0.43% | 2.76x | STRONG 88/100 | VERY_HIGH 82/100 | Watch |
| 3 | PAXG/USD | 3733.95 | 67.84 | -0.05% | 3.52x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.0951 | 67.24 | -1.18% | 2.45x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 5 | MEGA/USD | 0.038 | 60.62 | +0.03% | 2.51x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 6 | FIGHT/USD | 0.02091 | 57.21 | +0.05% | 1.86x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 7 | ARB/USD | 0.1215 | 55.34 | -0.41% | 3.96x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 8 | XAUT/USD | 3738.3 | 52.36 | -0.04% | 1.29x | WEAK 36/100 | HIGH 61/100 | Watch |
| 9 | STABLE/USD | 0.0225 | 40.58 | +0.54% | 0.37x | WEAK 40/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.8308 | 75.25 | +0.43% | 2.76x | 2042 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

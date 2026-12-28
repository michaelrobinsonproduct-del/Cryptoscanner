# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T15:32:42.279697+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52326327314
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0ae63f8746ea225e4b4fa48c056fdc15317680b (atomic ledger/results publication)
**Ledger generation:** 5683 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.995 | 97.404 | 87.822 | +5.62% | +0.50% | 1.71x | 9.1 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AKE/USD | 0.00038022 | 81.600 | 62.274 | +7.53% | +0.87% | 2.83x | 28.3 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4698 | 62.467 | 62.699 | +10.43% | +0.70% | 0.62x | 30.2 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10442 | 54.299 | 52.930 | +2.16% | -0.25% | 1.26x | 8.6 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00899 | 53.336 | 40.839 | +2.39% | -0.11% | 2.31x | 22.2 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | JTO/USD | 0.16485 | 50.163 | 39.267 | +1.92% | -0.82% | 2.53x | 9.7 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | CAP/USD | 0.10247 | 44.870 | 33.383 | +1.20% | -0.70% | 9.61x | 31.1 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.11514 | 34.288 | 36.891 | +1.62% | +0.69% | 0.40x | 30.4 | 2026-12-28T15:32:37.347828+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.822 | 33.995 | +0.50% | 1.71x |
| 2 | RIVER/USD | 62.699 | 1.4698 | +0.70% | 0.62x |
| 3 | AKE/USD | 62.274 | 0.00038022 | +0.87% | 2.83x |
| 4 | ALGO/USD | 52.930 | 0.10442 | -0.25% | 1.26x |
| 5 | MON/USD | 40.839 | 0.00899 | -0.11% | 2.31x |
| 6 | JTO/USD | 39.267 | 0.16485 | -0.82% | 2.53x |
| 7 | USELESS/USD | 36.891 | 0.11514 | +0.69% | 0.40x |
| 8 | CAP/USD | 33.383 | 0.10247 | -0.70% | 9.61x |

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

- Persisted scans: 5683; predictions: 54532; observations: 3431850.
- Matured sampled outcomes across 1/6/24/48h: 166389; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52326327314 · **Generation:** 5683 · **Legacy run:** 52326327314
**Main quote time:** 2026-12-28T15:32:42.279697+00:00 · **Legacy report time:** 2026-12-28T15:33:13.113227+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.995 | 97.40 | +0.50% | 1.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD ⭐ | 0.00038022 | 81.60 | +0.87% | 2.83x | STRONG 96/100 | VERY_HIGH 79/100 | Watch |
| 3 | RIVER/USD | 1.4698 | 62.47 | +0.70% | 0.62x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 4 | ALGO/USD | 0.10442 | 54.30 | -0.25% | 1.26x | WEAK 37/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00899 | 53.34 | -0.11% | 2.31x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 6 | JTO/USD | 0.16485 | 50.16 | -0.82% | 2.53x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 7 | CAP/USD | 0.10247 | 44.87 | -0.70% | 9.61x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 8 | USELESS/USD | 0.11514 | 34.29 | +0.69% | 0.40x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 34.05 | 95.57 | +0.50% | 1.71x | 7049 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD ⭐ | 0.00038022 | 80.75 | +0.87% | 2.83x | 3424 | STRONG 95/100 | VERY_HIGH 79/100 | Watch |
| 3 | DGAI/USD | 0.71547 | 35.74 | +0.14% | 1.28x | 42087 | WEAK 33/100 | HIGH 67/100 | Do nothing |

**Same-run overlap:** VVV/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

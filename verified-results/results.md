# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T12:26:05.901459+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51946747005
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4d68bde67367a8a43e5de7b39e2883c5bce85d5 (atomic ledger/results publication)
**Ledger generation:** 5473 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.108728 | 78.332 | 63.355 | +3.77% | -0.00% | 9.65x | 4.9 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.0911 | 66.574 | 53.595 | +2.69% | -0.40% | 3.00x | 8.8 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00911 | 61.665 | 61.453 | +5.93% | -0.11% | 1.08x | 22.0 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | WEAK 31/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | DGAI/USD | 0.72601 | 58.650 | 59.343 | +2.94% | -0.04% | 0.95x | 9.8 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | TAO/USD | 176.0908 | 54.152 | 62.157 | +1.36% | +0.03% | 0.19x | 4.7 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 32.649 | 50.504 | 34.936 | +0.63% | +0.11% | 3.40x | 8.9 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02471 | 38.480 | 38.451 | +1.40% | -0.12% | 1.06x | 8.1 | 2026-12-26T12:26:02.254916+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 63.355 | 0.108728 | -0.00% | 9.65x |
| 2 | TAO/USD | 62.157 | 176.0908 | +0.03% | 0.19x |
| 3 | FUN/USD | 61.453 | 0.00911 | -0.11% | 1.08x |
| 4 | DGAI/USD | 59.343 | 0.72601 | -0.04% | 0.95x |
| 5 | CC/USD | 53.595 | 0.0911 | -0.40% | 3.00x |
| 6 | KAS/USD | 38.451 | 0.02471 | -0.12% | 1.06x |
| 7 | VVV/USD | 34.936 | 32.649 | +0.11% | 3.40x |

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

- Persisted scans: 5473; predictions: 53029; observations: 3305028.
- Matured sampled outcomes across 1/6/24/48h: 159609; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51946747005 · **Generation:** 5473 · **Legacy run:** 51946747005
**Main quote time:** 2026-12-26T12:26:05.901459+00:00 · **Legacy report time:** 2026-12-26T12:26:31.484535+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.108728 | 78.33 | -0.00% | 9.65x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.0911 | 66.57 | -0.40% | 3.00x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | FUN/USD | 0.00911 | 61.67 | -0.11% | 1.08x | WEAK 31/100 | EXTREME 92/100 | Do nothing |
| 4 | DGAI/USD | 0.72601 | 58.65 | -0.04% | 0.95x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | TAO/USD | 176.0908 | 54.15 | +0.03% | 0.19x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD ⭐ | 32.649 | 50.50 | +0.11% | 3.40x | STRONG 80/100 | HIGH 60/100 | Watch |
| 7 | KAS/USD | 0.02471 | 38.48 | -0.12% | 1.06x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.649 | 40.90 | +0.11% | 3.40x | 3006 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

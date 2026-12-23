# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T13:25:23.350375+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51342160976
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc2e484665ba6121de90351f826ddf72c4626c81 (atomic ledger/results publication)
**Ledger generation:** 5156 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00857 | 75.780 | 79.941 | +7.26% | -0.35% | 0.76x | 11.7 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | VVV/USD | 30.342 | 62.475 | 67.008 | +2.64% | -0.11% | 0.60x | 6.9 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40901 | 42.955 | 36.860 | +1.37% | +0.56% | 1.33x | 10.3 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.1582 | 40.587 | 47.044 | +0.88% | +0.30% | 0.21x | 7.0 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XTEN/USD | 0.1686 | 37.552 | 23.145 | +0.96% | -0.12% | 3.60x | 29.7 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | WEAK 39/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | VIRTUAL/USD | 0.2993 | 22.484 | 31.849 | +1.22% | -0.93% | 0.53x | 16.7 | 2026-12-23T13:25:16.695355+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.941 | 0.00857 | -0.35% | 0.76x |
| 2 | VVV/USD | 67.008 | 30.342 | -0.11% | 0.60x |
| 3 | ONDO/USD | 47.044 | 0.1582 | +0.30% | 0.21x |
| 4 | ASTER/USD | 36.860 | 0.40901 | +0.56% | 1.33x |
| 5 | VIRTUAL/USD | 31.849 | 0.2993 | -0.93% | 0.53x |
| 6 | XTEN/USD | 23.145 | 0.1686 | -0.12% | 3.60x |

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

- Persisted scans: 5156; predictions: 49894; observations: 3114008.
- Matured sampled outcomes across 1/6/24/48h: 146842; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1056 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51342160976 · **Generation:** 5156 · **Legacy run:** 51342160976
**Main quote time:** 2026-12-23T13:25:23.350375+00:00 · **Legacy report time:** 2026-12-23T13:26:20.399953+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00857 | 75.78 | -0.35% | 0.76x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 2 | VVV/USD | 30.342 | 62.48 | -0.11% | 0.60x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40901 | 42.96 | +0.56% | 1.33x | STRONG 71/100 | HIGH 66/100 | Watch |
| 4 | ONDO/USD | 0.1582 | 40.59 | +0.30% | 0.21x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | XTEN/USD | 0.1686 | 37.55 | -0.12% | 3.60x | WEAK 39/100 | EXTREME 85/100 | Do nothing |
| 6 | VIRTUAL/USD | 0.2993 | 22.48 | -0.93% | 0.53x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.40901 | 34.29 | +0.56% | 1.33x | 1611 | MODERATE 67/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

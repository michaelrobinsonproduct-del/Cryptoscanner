# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T09:44:28.278339+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51300166629
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 839b7d160a28c1203649f1ff037bff1c6d491a9d (atomic ledger/results publication)
**Ledger generation:** 5137 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.80802 | 68.373 | 75.449 | +8.19% | -1.26% | 0.92x | 29.4 | 2026-12-23T09:44:22.245231+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | MON/USD | 0.00835 | 58.189 | 58.397 | +4.51% | +0.97% | 0.49x | 24.1 | 2026-12-23T09:44:22.245231+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | VIRTUAL/USD | 0.2986 | 49.798 | 33.286 | +0.98% | +0.30% | 12.88x | 10.1 | 2026-12-23T09:44:22.245231+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15828 | 48.801 | 46.314 | +0.93% | -0.13% | 1.31x | 10.8 | 2026-12-23T09:44:22.245231+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7698 | 28.824 | 36.117 | +1.25% | +0.41% | 0.07x | 9.1 | 2026-12-23T09:44:22.245231+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 75.449 | 0.80802 | -1.26% | 0.92x |
| 2 | MON/USD | 58.397 | 0.00835 | +0.97% | 0.49x |
| 3 | ONDO/USD | 46.314 | 0.15828 | -0.13% | 1.31x |
| 4 | TRUMP/USD | 36.117 | 0.7698 | +0.41% | 0.07x |
| 5 | VIRTUAL/USD | 33.286 | 0.2986 | +0.30% | 12.88x |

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

- Persisted scans: 5137; predictions: 49806; observations: 3102589.
- Matured sampled outcomes across 1/6/24/48h: 146342; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1035 (sampled only; not a success-rate estimate).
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

**Writer:** 51300166629 · **Generation:** 5137 · **Legacy run:** 51300166629
**Main quote time:** 2026-12-23T09:44:28.278339+00:00 · **Legacy report time:** 2026-12-23T09:45:17.927666+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.80802 | 68.37 | -1.26% | 0.92x | WEAK 29/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | MON/USD ⭐ | 0.00835 | 58.19 | +0.97% | 0.49x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 3 | VIRTUAL/USD | 0.2986 | 49.80 | +0.30% | 12.88x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 4 | ONDO/USD | 0.15828 | 48.80 | -0.13% | 1.31x | WEAK 39/100 | HIGH 67/100 | Watch |
| 5 | TRUMP/USD | 0.7698 | 28.82 | +0.41% | 0.07x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0083 | 76.03 | +0.36% | 1.26x | 5765 | STRONG 78/100 | HIGH 61/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T17:07:58.948401+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51388475676
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 116e5f7f64b9ebb93aa960f8b8bf07dcd51f44d8 (atomic ledger/results publication)
**Ledger generation:** 5176 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2589 | 69.017 | 57.498 | +3.93% | -0.70% | 3.16x | 11.6 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 29.98 | 66.692 | 57.972 | +1.41% | -0.28% | 2.01x | 8.4 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00842 | 64.659 | 67.738 | +5.38% | +0.12% | 0.63x | 23.8 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1226 | 61.342 | 46.748 | +0.82% | -0.08% | 2.59x | 8.2 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.15736 | 56.704 | 39.571 | +0.34% | +0.43% | 4.05x | 10.2 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VIRTUAL/USD | 0.3031 | 34.694 | 40.919 | +2.50% | -0.03% | 0.39x | 16.6 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | KAS/USD | 0.02261 | 33.493 | 34.417 | +1.44% | -0.31% | 1.06x | 22.2 | 2026-12-23T17:07:54.233710+00:00 | Not calibrated | WEAK 17/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 67.738 | 0.00842 | +0.12% | 0.63x |
| 2 | VVV/USD | 57.972 | 29.98 | -0.28% | 2.01x |
| 3 | WLD/USD | 57.498 | 0.2589 | -0.70% | 3.16x |
| 4 | ENA/USD | 46.748 | 0.1226 | -0.08% | 2.59x |
| 5 | VIRTUAL/USD | 40.919 | 0.3031 | -0.03% | 0.39x |
| 6 | ONDO/USD | 39.571 | 0.15736 | +0.43% | 4.05x |
| 7 | KAS/USD | 34.417 | 0.02261 | -0.31% | 1.06x |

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

- Persisted scans: 5176; predictions: 49998; observations: 3126028.
- Matured sampled outcomes across 1/6/24/48h: 147401; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1064 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51388475676 · **Generation:** 5176 · **Legacy run:** 51388475676
**Main quote time:** 2026-12-23T17:07:58.948401+00:00 · **Legacy report time:** 2026-12-23T17:08:43.311041+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2589 | 69.02 | -0.70% | 3.16x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 29.98 | 66.69 | -0.28% | 2.01x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00842 | 64.66 | +0.12% | 0.63x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 4 | ENA/USD | 0.1226 | 61.34 | -0.08% | 2.59x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | ONDO/USD ⭐ | 0.15736 | 56.70 | +0.43% | 4.05x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 6 | VIRTUAL/USD | 0.3031 | 34.69 | -0.03% | 0.39x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 7 | KAS/USD | 0.02261 | 33.49 | -0.31% | 1.06x | WEAK 17/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15728 | 42.14 | +0.43% | 4.05x | 11230 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

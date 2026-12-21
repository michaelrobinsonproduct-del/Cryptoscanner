# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T14:38:53.238566+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50822599123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f1a7fcf3829578a56c1c93654a00ba613f0e5587 (atomic ledger/results publication)
**Ledger generation:** 4891 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AUD/USD | 0.64823 | 54.326 | 39.356 | +0.29% | -0.01% | 3.23x | 1.1 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3227 | 48.544 | 49.062 | +3.46% | +0.37% | 0.76x | 12.4 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | CFG/USD | 0.05502 | 39.161 | 54.839 | +7.88% | -1.29% | 0.08x | 42.0 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | PROS/USD | 0.6776 | 35.090 | 34.781 | +1.53% | +0.79% | 0.64x | 16.2 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | CC/USD | 0.07646 | 30.281 | 32.258 | +0.46% | +0.35% | 0.62x | 6.5 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | DRIFT/USD | 0.005941 | 17.735 | 24.031 | +0.68% | +0.32% | 0.21x | 23.6 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 3.8041 | 17.640 | 28.233 | +0.97% | -1.43% | 0.66x | 23.7 | 2026-12-21T14:38:49.702542+00:00 | Not calibrated | WEAK 4/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CFG/USD | 54.839 | 0.05502 | -1.29% | 0.08x |
| 2 | ENSO/USD | 49.062 | 0.3227 | +0.37% | 0.76x |
| 3 | AUD/USD | 39.356 | 0.64823 | -0.01% | 3.23x |
| 4 | PROS/USD | 34.781 | 0.6776 | +0.79% | 0.64x |
| 5 | CC/USD | 32.258 | 0.07646 | +0.35% | 0.62x |
| 6 | PIEVERSE/USD | 28.233 | 3.8041 | -1.43% | 0.66x |
| 7 | DRIFT/USD | 24.031 | 0.005941 | +0.32% | 0.21x |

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

- Persisted scans: 4891; predictions: 47866; observations: 2955284.
- Matured sampled outcomes across 1/6/24/48h: 141063; gap abstentions: 47595. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50822599123 · **Generation:** 4891 · **Legacy run:** 50822599123
**Main quote time:** 2026-12-21T14:38:53.238566+00:00 · **Legacy report time:** 2026-12-21T14:39:37.943196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD | 0.64823 | 54.33 | -0.01% | 3.23x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 2 | ENSO/USD | 0.3227 | 48.54 | +0.37% | 0.76x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 3 | CFG/USD | 0.05502 | 39.16 | -1.29% | 0.08x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 4 | PROS/USD | 0.6776 | 35.09 | +0.79% | 0.64x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 5 | CC/USD | 0.07646 | 30.28 | +0.35% | 0.62x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 6 | DRIFT/USD | 0.005941 | 17.73 | +0.32% | 0.21x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 7 | PIEVERSE/USD | 3.8041 | 17.64 | -1.43% | 0.66x | WEAK 4/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00039649 | 35.14 | +0.92% | 4.36x | 3713 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

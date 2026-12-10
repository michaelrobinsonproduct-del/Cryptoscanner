# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T00:14:44.714825+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48437160523
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27ae5ce902f504ce602971e814d0c7187af45e93 (atomic ledger/results publication)
**Ledger generation:** 3608 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.0772 | 38.495 | 37.267 | +0.39% | +0.05% | 1.10x | 18.1 | 2026-12-10T00:14:40.787425+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02402 | 20.727 | 27.254 | +0.38% | +0.13% | 0.28x | 16.7 | 2026-12-10T00:14:40.787425+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 3 | FUN/USD | 0.01082 | 20.499 | 20.460 | +0.46% | +0.46% | 0.77x | 27.8 | 2026-12-10T00:14:40.787425+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | PONS/USD | 0.1464 | 13.070 | 22.010 | +1.39% | -1.10% | 0.65x | 41.0 | 2026-12-10T00:14:40.787425+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 37.267 | 0.0772 | +0.05% | 1.10x |
| 2 | XDC/USD | 27.254 | 0.02402 | +0.13% | 0.28x |
| 3 | PONS/USD | 22.010 | 0.1464 | -1.10% | 0.65x |
| 4 | FUN/USD | 20.460 | 0.01082 | +0.46% | 0.77x |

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

- Persisted scans: 3608; predictions: 34007; observations: 2186150.
- Matured sampled outcomes across 1/6/24/48h: 95498; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48437160523 · **Generation:** 3608 · **Legacy run:** 48437160523
**Main quote time:** 2026-12-10T00:14:44.714825+00:00 · **Legacy report time:** 2026-12-10T00:15:18.413303+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.0772 | 38.49 | +0.05% | 1.10x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | XDC/USD | 0.02402 | 20.73 | +0.13% | 0.28x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 3 | FUN/USD ⭐ | 0.01082 | 20.50 | +0.46% | 0.77x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 4 | PONS/USD | 0.1464 | 13.07 | -1.10% | 0.65x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.0772 | 42.32 | +0.51% | 2.49x | 14321 | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 2 | HBAR/USD | 0.04894 | 42.32 | +0.18% | 1.98x | 7074 | MODERATE 56/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD ⭐ | 0.01082 | 33.82 | +0.46% | 2.05x | 2983 | STRONG 82/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TRUST/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

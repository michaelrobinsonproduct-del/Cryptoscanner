# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T03:51:48.063182+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48466664763
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51be727e0e2046bce7c2332271c6a09c18e7f1ed (atomic ledger/results publication)
**Ledger generation:** 3627 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 362.28 | 80.581 | 62.667 | +1.41% | +0.58% | 3.33x | 4.4 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.51 | 71.643 | 64.599 | +2.64% | -0.51% | 1.96x | 9.4 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 798.44 | 67.251 | 55.466 | +0.47% | -0.64% | 4.27x | 5.6 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.08163 | 61.891 | 66.385 | +6.15% | -0.27% | 0.68x | 39.2 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | TAO/USD | 150.6973 | 47.155 | 54.486 | +0.38% | -0.11% | 0.32x | 6.4 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ZAMA/USD | 0.04118 | 42.588 | 35.003 | +1.30% | -1.48% | 2.87x | 9.7 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | EUL/USD | 0.7408 | 36.791 | 38.948 | +1.90% | +0.91% | 0.33x | 10.8 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | WEAK 43/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4512 | 35.047 | 32.472 | +0.88% | -0.06% | 1.29x | 12.4 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | FET/USD | 0.0874 | 33.851 | 39.212 | +0.58% | -0.68% | 0.80x | 22.9 | 2026-12-10T03:51:40.486427+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 66.385 | 0.08163 | -0.27% | 0.68x |
| 2 | VVV/USD | 64.599 | 25.51 | -0.51% | 1.96x |
| 3 | XMR/USD | 62.667 | 362.28 | +0.58% | 3.33x |
| 4 | ZEC/USD | 55.466 | 798.44 | -0.64% | 4.27x |
| 5 | TAO/USD | 54.486 | 150.6973 | -0.11% | 0.32x |
| 6 | FET/USD | 39.212 | 0.0874 | -0.68% | 0.80x |
| 7 | EUL/USD | 38.948 | 0.7408 | +0.91% | 0.33x |
| 8 | ZAMA/USD | 35.003 | 0.04118 | -1.48% | 2.87x |
| 9 | PEARL/USD | 32.472 | 1.4512 | -0.06% | 1.29x |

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

- Persisted scans: 3627; predictions: 34095; observations: 2197512.
- Matured sampled outcomes across 1/6/24/48h: 96051; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 636 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48466664763 · **Generation:** 3627 · **Legacy run:** 48466664763
**Main quote time:** 2026-12-10T03:51:48.063182+00:00 · **Legacy report time:** 2026-12-10T03:52:29.933061+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 362.28 | 80.58 | +0.58% | 3.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 25.51 | 71.64 | -0.51% | 1.96x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 798.44 | 67.25 | -0.64% | 4.27x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | TRUST/USD | 0.08163 | 61.89 | -0.27% | 0.68x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 5 | TAO/USD | 150.6973 | 47.16 | -0.11% | 0.32x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ZAMA/USD | 0.04118 | 42.59 | -1.48% | 2.87x | MODERATE 51/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | EUL/USD | 0.7408 | 36.79 | +0.91% | 0.33x | WEAK 43/100 | EXTREME 88/100 | Do nothing |
| 8 | PEARL/USD | 1.4512 | 35.05 | -0.06% | 1.29x | WEAK 23/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | FET/USD | 0.0874 | 33.85 | -0.68% | 0.80x | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 362.28 | 71.50 | +0.58% | 3.33x | 8246 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

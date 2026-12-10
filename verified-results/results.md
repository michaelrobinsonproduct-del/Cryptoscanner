# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:29:41.993112+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48535074792
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 19686da65d0ba42d918bb8b9434897c4b66c32ad (atomic ledger/results publication)
**Ledger generation:** 3670 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 578; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.762 | 85.982 | 75.254 | +3.65% | -0.85% | 18.63x | 9.3 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 800.53 | 73.368 | 57.502 | +0.73% | +0.17% | 6.37x | 5.2 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FET/USD | 0.0892 | 64.124 | 56.593 | +2.65% | +1.71% | 0.90x | 11.2 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02461 | 62.576 | 44.916 | +2.84% | +0.53% | 6.08x | 16.3 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TAO/USD | 150.9416 | 61.984 | 55.767 | +0.54% | +0.54% | 1.35x | 6.1 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5417 | 59.765 | 50.711 | +0.59% | +0.11% | 1.85x | 3.7 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | FIL/USD | 0.4037 | 42.984 | 32.065 | +0.40% | +0.62% | 1.78x | 7.4 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 8 | AAVE/USD | 92.96 | 41.660 | 51.845 | +0.32% | -0.47% | 0.22x | 4.3 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.4794 | 36.392 | 43.790 | +2.84% | -0.30% | 0.41x | 17.6 | 2026-12-10T11:29:33.526232+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 75.254 | 25.762 | -0.85% | 18.63x |
| 2 | ZEC/USD | 57.502 | 800.53 | +0.17% | 6.37x |
| 3 | FET/USD | 56.593 | 0.0892 | +1.71% | 0.90x |
| 4 | TAO/USD | 55.767 | 150.9416 | +0.54% | 1.35x |
| 5 | AAVE/USD | 51.845 | 92.96 | -0.47% | 0.22x |
| 6 | DOT/USD | 50.711 | 0.5417 | +0.11% | 1.85x |
| 7 | XDC/USD | 44.916 | 0.02461 | +0.53% | 6.08x |
| 8 | PEARL/USD | 43.790 | 1.4794 | -0.30% | 0.41x |
| 9 | FIL/USD | 32.065 | 0.4037 | +0.62% | 1.78x |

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

- Persisted scans: 3670; predictions: 34457; observations: 2223182.
- Matured sampled outcomes across 1/6/24/48h: 97193; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48535074792 · **Generation:** 3670 · **Legacy run:** 48535074792
**Main quote time:** 2026-12-10T11:29:41.993112+00:00 · **Legacy report time:** 2026-12-10T11:30:29.586603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.762 | 85.98 | -0.85% | 18.63x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 800.53 | 73.37 | +0.17% | 6.37x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | FET/USD ⭐ | 0.0892 | 64.12 | +1.71% | 0.90x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 4 | XDC/USD ⭐ | 0.02461 | 62.58 | +0.53% | 6.08x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 5 | TAO/USD | 150.9416 | 61.98 | +0.54% | 1.35x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | DOT/USD | 0.5417 | 59.76 | +0.11% | 1.85x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 7 | FIL/USD | 0.4037 | 42.98 | +0.62% | 1.78x | MODERATE 66/100 | HIGH 60/100 | Watch |
| 8 | AAVE/USD | 92.96 | 41.66 | -0.47% | 0.22x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.4794 | 36.39 | -0.30% | 0.41x | WEAK 18/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.0246 | 68.70 | +1.07% | 3.94x | 4141 | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0893 | 67.44 | +0.79% | 1.43x | 6639 | STRONG 79/100 | HIGH 67/100 | Watch |

**Same-run overlap:** FET/USD, XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

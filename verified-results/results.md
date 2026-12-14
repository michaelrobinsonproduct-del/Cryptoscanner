# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T20:17:36.766062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49382332984
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5940b8aebcc85b20b6acd0c783b476fc99d772d4 (atomic ledger/results publication)
**Ledger generation:** 4154 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04114 | 71.097 | 77.912 | +7.11% | +0.15% | 0.25x | 17.0 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.89 | 56.107 | 57.587 | +0.72% | -0.45% | 1.08x | 4.9 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09343 | 54.193 | 39.707 | +0.52% | +0.36% | 2.27x | 11.8 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CRO/USD | 0.03646 | 46.308 | 58.844 | +10.59% | -1.00% | 0.25x | 38.5 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 13/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | LTC/USD | 40.14 | 43.681 | 54.608 | +0.30% | -0.99% | 0.40x | 5.0 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.278077 | 40.727 | 42.005 | +0.68% | -0.06% | 0.90x | 0.7 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | FIGHT/USD | 0.03866 | 31.372 | 36.038 | +2.22% | -2.18% | 1.62x | 26.0 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07045 | 29.448 | 35.584 | +0.46% | +0.09% | 0.34x | 5.7 | 2026-12-14T20:17:30.808500+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 77.912 | 0.04114 | +0.15% | 0.25x |
| 2 | CRO/USD | 58.844 | 0.03646 | -1.00% | 0.25x |
| 3 | HYPE/USD | 57.587 | 61.89 | -0.45% | 1.08x |
| 4 | LTC/USD | 54.608 | 40.14 | -0.99% | 0.40x |
| 5 | TRX/USD | 42.005 | 0.278077 | -0.06% | 0.90x |
| 6 | ALGO/USD | 39.707 | 0.09343 | +0.36% | 2.27x |
| 7 | FIGHT/USD | 36.038 | 0.03866 | -2.18% | 1.62x |
| 8 | CC/USD | 35.584 | 0.07045 | +0.09% | 0.34x |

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

- Persisted scans: 4154; predictions: 39996; observations: 2513054.
- Matured sampled outcomes across 1/6/24/48h: 118897; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49382332984 · **Generation:** 4154 · **Legacy run:** 49382332984
**Main quote time:** 2026-12-14T20:17:36.766062+00:00 · **Legacy report time:** 2026-12-14T20:17:57.395286+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04114 | 71.10 | +0.15% | 0.25x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | HYPE/USD | 61.89 | 56.11 | -0.45% | 1.08x | WEAK 38/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.09343 | 54.19 | +0.36% | 2.27x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | CRO/USD | 0.03646 | 46.31 | -1.00% | 0.25x | WEAK 13/100 | EXTREME 97/100 | Do nothing |
| 5 | LTC/USD | 40.14 | 43.68 | -0.99% | 0.40x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRX/USD | 0.278077 | 40.73 | -0.06% | 0.90x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 7 | FIGHT/USD | 0.03866 | 31.37 | -2.18% | 1.62x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | CC/USD | 0.07045 | 29.45 | +0.09% | 0.34x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

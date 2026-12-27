# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T05:06:52.464097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52059891670
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45484e9e23b1bf0bdcf0be7af23f56183a3f237f (atomic ledger/results publication)
**Ledger generation:** 5541 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06165 | 51.079 | 36.484 | +1.05% | -0.08% | 4.94x | 13.0 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03925 | 50.948 | 52.618 | +2.37% | +0.15% | 0.76x | 5.1 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 807.79 | 50.251 | 57.438 | +0.52% | +0.30% | 0.13x | 2.4 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.69935 | 46.857 | 44.989 | +1.49% | +0.43% | 0.97x | 17.5 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10662 | 44.189 | 39.748 | +0.43% | +0.03% | 1.43x | 7.5 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.2326 | 40.670 | 41.123 | +1.87% | +0.69% | 0.61x | 8.1 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | GWEI/USD | 0.016814 | 33.326 | 36.324 | +2.49% | -0.27% | 0.84x | 25.6 | 2026-12-27T05:06:48.961020+00:00 | Not calibrated | WEAK 12/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 57.438 | 807.79 | +0.30% | 0.13x |
| 2 | NIGHT/USD | 52.618 | 0.03925 | +0.15% | 0.76x |
| 3 | DGAI/USD | 44.989 | 0.69935 | +0.43% | 0.97x |
| 4 | RIVER/USD | 41.123 | 1.2326 | +0.69% | 0.61x |
| 5 | ALGO/USD | 39.748 | 0.10662 | +0.03% | 1.43x |
| 6 | STRK/USD | 36.484 | 0.06165 | -0.08% | 4.94x |
| 7 | GWEI/USD | 36.324 | 0.016814 | -0.27% | 0.84x |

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

- Persisted scans: 5541; predictions: 53400; observations: 3346060.
- Matured sampled outcomes across 1/6/24/48h: 161938; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52059891670 · **Generation:** 5541 · **Legacy run:** 52059891670
**Main quote time:** 2026-12-27T05:06:52.464097+00:00 · **Legacy report time:** 2026-12-27T05:07:19.907938+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06165 | 51.08 | -0.08% | 4.94x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 2 | NIGHT/USD | 0.03925 | 50.95 | +0.15% | 0.76x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 807.79 | 50.25 | +0.30% | 0.13x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD | 0.69935 | 46.86 | +0.43% | 0.97x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD | 0.10662 | 44.19 | +0.03% | 1.43x | MODERATE 57/100 | HIGH 55/100 | Watch |
| 6 | RIVER/USD | 1.2326 | 40.67 | +0.69% | 0.61x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 7 | GWEI/USD | 0.016814 | 33.33 | -0.27% | 0.84x | WEAK 12/100 | EXTREME 85/100 | Do nothing |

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

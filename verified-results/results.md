# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T13:41:51.602058+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52116374149
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa4ba6a5f8cd2ecd120b369875df55517a8f0e4d (atomic ledger/results publication)
**Ledger generation:** 5576 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49428.5 | 67.228 | 56.842 | +0.26% | -0.92% | 10.27x | 0.0 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 42.6 | 62.848 | 50.419 | +1.00% | -0.51% | 3.43x | 4.7 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2412 | 61.399 | 45.753 | +2.58% | +0.13% | 3.05x | 8.9 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 4 | TAO/USD | 186.179 | 61.146 | 53.056 | +0.26% | -1.38% | 6.38x | 7.5 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03876 | 56.328 | 45.808 | +1.10% | -0.64% | 2.37x | 2.6 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.70123 | 54.213 | 51.902 | +1.76% | +0.21% | 1.13x | 6.4 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.287121 | 51.581 | 36.977 | +0.49% | -0.08% | 4.90x | 0.7 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | AERO/USD | 0.4132 | 26.919 | 27.591 | +0.71% | -1.08% | 1.47x | 17.0 | 2026-12-27T13:41:46.420664+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.842 | 49428.5 | -0.92% | 10.27x |
| 2 | TAO/USD | 53.056 | 186.179 | -1.38% | 6.38x |
| 3 | DGAI/USD | 51.902 | 0.70123 | +0.21% | 1.13x |
| 4 | LTC/USD | 50.419 | 42.6 | -0.51% | 3.43x |
| 5 | NIGHT/USD | 45.808 | 0.03876 | -0.64% | 2.37x |
| 6 | RIVER/USD | 45.753 | 1.2412 | +0.13% | 3.05x |
| 7 | TRX/USD | 36.977 | 0.287121 | -0.08% | 4.90x |
| 8 | AERO/USD | 27.591 | 0.4132 | -1.08% | 1.47x |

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

- Persisted scans: 5576; predictions: 53784; observations: 3367199.
- Matured sampled outcomes across 1/6/24/48h: 163028; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52116374149 · **Generation:** 5576 · **Legacy run:** 52116374149
**Main quote time:** 2026-12-27T13:41:51.602058+00:00 · **Legacy report time:** 2026-12-27T13:42:22.592173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49428.5 | 67.23 | -0.92% | 10.27x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 42.6 | 62.85 | -0.51% | 3.43x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | RIVER/USD ⭐ | 1.2412 | 61.40 | +0.13% | 3.05x | STRONG 86/100 | HIGH 60/100 | Watch |
| 4 | TAO/USD | 186.179 | 61.15 | -1.38% | 6.38x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 5 | NIGHT/USD | 0.03876 | 56.33 | -0.64% | 2.37x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | DGAI/USD ⭐ | 0.70123 | 54.21 | +0.21% | 1.13x | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.287121 | 51.58 | -0.08% | 4.90x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | AERO/USD | 0.4132 | 26.92 | -1.08% | 1.47x | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2405 | 57.25 | +0.13% | 3.05x | 2080 | STRONG 84/100 | HIGH 60/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.70171 | 53.53 | +0.21% | 1.13x | 37469 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** RIVER/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

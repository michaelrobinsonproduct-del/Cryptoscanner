# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T18:08:52.208524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49866040002
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 08fc6960ac88c8fa877bc8f219720edf4e41ce19 (atomic ledger/results publication)
**Ledger generation:** 4407 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.564e-06 | 75.297 | 65.420 | +3.10% | +0.45% | 1.76x | 2.8 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2005 | 71.529 | 75.139 | +7.68% | +0.65% | 0.31x | 5.0 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | BASED/USD | 0.05253 | 67.541 | 72.401 | +6.27% | -0.70% | 0.86x | 15.3 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | TAO/USD | 147.0612 | 57.964 | 64.587 | +1.84% | -0.11% | 0.39x | 6.5 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 62.29 | 57.140 | 57.131 | +0.42% | -0.27% | 1.14x | 1.6 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1041 | 53.426 | 56.555 | +4.94% | +0.10% | 0.64x | 19.3 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 42/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 4.5856 | 52.445 | 56.148 | +4.28% | -0.55% | 0.90x | 13.1 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | ZRO/USD | 0.618 | 52.059 | 36.242 | +2.49% | +0.16% | 3.85x | 32.4 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7785 | 41.851 | 49.284 | +2.70% | -0.26% | 0.38x | 10.3 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.0971 | 39.333 | 38.856 | +0.73% | +0.10% | 1.00x | 20.6 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | BAT/USD | 0.05615 | 23.629 | 27.245 | +0.27% | +0.36% | 0.46x | 10.7 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | WLFI/USD | 0.00614 | 15.605 | 17.340 | +0.33% | -0.49% | 1.07x | 32.6 | 2026-12-16T18:08:43.830700+00:00 | Not calibrated | WEAK 8/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 75.139 | 0.2005 | +0.65% | 0.31x |
| 2 | BASED/USD | 72.401 | 0.05253 | -0.70% | 0.86x |
| 3 | PEPE/USD | 65.420 | 3.564e-06 | +0.45% | 1.76x |
| 4 | TAO/USD | 64.587 | 147.0612 | -0.11% | 0.39x |
| 5 | HYPE/USD | 57.131 | 62.29 | -0.27% | 1.14x |
| 6 | WIF/USD | 56.555 | 0.1041 | +0.10% | 0.64x |
| 7 | PIEVERSE/USD | 56.148 | 4.5856 | -0.55% | 0.90x |
| 8 | TRUMP/USD | 49.284 | 0.7785 | -0.26% | 0.38x |
| 9 | ENA/USD | 38.856 | 0.0971 | +0.10% | 1.00x |
| 10 | ZRO/USD | 36.242 | 0.618 | +0.16% | 3.85x |
| 11 | BAT/USD | 27.245 | 0.05615 | +0.36% | 0.46x |
| 12 | WLFI/USD | 17.340 | 0.00614 | -0.49% | 1.07x |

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

- Persisted scans: 4407; predictions: 42769; observations: 2664260.
- Matured sampled outcomes across 1/6/24/48h: 125872; gap abstentions: 40183. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49866040002 · **Generation:** 4407 · **Legacy run:** 49866040002
**Main quote time:** 2026-12-16T18:08:52.208524+00:00 · **Legacy report time:** 2026-12-16T18:09:18.937844+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.564e-06 | 75.30 | +0.45% | 1.76x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD | 0.2005 | 71.53 | +0.65% | 0.31x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 3 | BASED/USD | 0.05253 | 67.54 | -0.70% | 0.86x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | TAO/USD | 147.0612 | 57.96 | -0.11% | 0.39x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | HYPE/USD | 62.29 | 57.14 | -0.27% | 1.14x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | WIF/USD | 0.1041 | 53.43 | +0.10% | 0.64x | WEAK 42/100 | EXTREME 88/100 | Do nothing |
| 7 | PIEVERSE/USD | 4.5856 | 52.45 | -0.55% | 0.90x | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | ZRO/USD ⭐ | 0.618 | 52.06 | +0.16% | 3.85x | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 9 | TRUMP/USD | 0.7785 | 41.85 | -0.26% | 0.38x | WEAK 21/100 | EXTREME 87/100 | Do nothing |
| 10 | ENA/USD | 0.0971 | 39.33 | +0.10% | 1.00x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | BAT/USD | 0.05615 | 23.63 | +0.36% | 0.46x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 12 | WLFI/USD | 0.00614 | 15.61 | -0.49% | 1.07x | WEAK 8/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.564e-06 | 76.41 | +0.45% | 1.76x | 4816 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ZRO/USD ⭐ | 0.618 | 53.77 | +0.16% | 3.85x | 1489 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PEPE/USD, ZRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

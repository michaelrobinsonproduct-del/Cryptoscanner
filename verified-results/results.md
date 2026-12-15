# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:47:45.156549+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49457425471
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae937c197cb9356ac62a0775193522efbc4bba52 (atomic ledger/results publication)
**Ledger generation:** 4200 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.0404 | 69.553 | 67.120 | +5.15% | -0.27% | 1.38x | 2.5 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.4511 | 67.708 | 49.803 | +3.42% | +0.58% | 9.71x | 22.3 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | QNT/USD | 112.69 | 61.685 | 48.351 | +1.35% | +0.18% | 2.24x | 8.0 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 356.12 | 61.497 | 58.639 | +0.82% | -0.25% | 1.41x | 4.2 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09266 | 49.414 | 51.752 | +1.82% | -0.04% | 0.79x | 9.7 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03475 | 48.987 | 52.782 | +0.99% | +0.84% | 0.20x | 2.9 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | MON/USD | 0.00753 | 47.277 | 60.609 | +3.58% | -1.31% | 0.32x | 13.3 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 24/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | TIA/USD | 0.2278 | 32.323 | 34.697 | +0.98% | -0.35% | 0.94x | 8.8 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.0999 | 31.425 | 40.745 | +0.40% | -0.20% | 0.17x | 10.0 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3674.6 | 28.400 | 38.142 | +0.76% | -0.03% | 0.04x | 0.3 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | FIGHT/USD | 0.04145 | 27.899 | 28.997 | +0.75% | +0.59% | 0.60x | 21.8 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07014 | 26.391 | 36.170 | +0.27% | -0.43% | 0.24x | 4.3 | 2026-12-15T03:47:35.830554+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SAPIEN/USD | 67.120 | 0.0404 | -0.27% | 1.38x |
| 2 | MON/USD | 60.609 | 0.00753 | -1.31% | 0.32x |
| 3 | XMR/USD | 58.639 | 356.12 | -0.25% | 1.41x |
| 4 | NIGHT/USD | 52.782 | 0.03475 | +0.84% | 0.20x |
| 5 | ALGO/USD | 51.752 | 0.09266 | -0.04% | 0.79x |
| 6 | ICNT/USD | 49.803 | 0.4511 | +0.58% | 9.71x |
| 7 | QNT/USD | 48.351 | 112.69 | +0.18% | 2.24x |
| 8 | ENA/USD | 40.745 | 0.0999 | -0.20% | 0.17x |
| 9 | XAUT/USD | 38.142 | 3674.6 | -0.03% | 0.04x |
| 10 | CC/USD | 36.170 | 0.07014 | -0.43% | 0.24x |
| 11 | TIA/USD | 34.697 | 0.2278 | -0.35% | 0.94x |
| 12 | FIGHT/USD | 28.997 | 0.04145 | +0.59% | 0.60x |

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

- Persisted scans: 4200; predictions: 40343; observations: 2540746.
- Matured sampled outcomes across 1/6/24/48h: 120432; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 978 (sampled only; not a success-rate estimate).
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

**Writer:** 49457425471 · **Generation:** 4200 · **Legacy run:** 49457425471
**Main quote time:** 2026-12-15T03:47:45.156549+00:00 · **Legacy report time:** 2026-12-15T03:48:12.613097+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.0404 | 69.55 | -0.27% | 1.38x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 2 | ICNT/USD ⭐ | 0.4511 | 67.71 | +0.58% | 9.71x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 112.69 | 61.69 | +0.18% | 2.24x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD | 356.12 | 61.50 | -0.25% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.09266 | 49.41 | -0.04% | 0.79x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 6 | NIGHT/USD | 0.03475 | 48.99 | +0.84% | 0.20x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | MON/USD | 0.00753 | 47.28 | -1.31% | 0.32x | WEAK 24/100 | EXTREME 86/100 | Do nothing |
| 8 | TIA/USD | 0.2278 | 32.32 | -0.35% | 0.94x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | ENA/USD | 0.0999 | 31.43 | -0.20% | 0.17x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | XAUT/USD | 3674.6 | 28.40 | -0.03% | 0.04x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | FIGHT/USD | 0.04145 | 27.90 | +0.59% | 0.60x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 12 | CC/USD | 0.07014 | 26.39 | -0.43% | 0.24x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.4511 | 76.95 | +0.58% | 9.71x | 6815 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 112.69 | 54.01 | +0.18% | 2.24x | 5684 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ICNT/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

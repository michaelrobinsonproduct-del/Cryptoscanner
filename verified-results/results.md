# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T09:14:46.097627+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51294419653
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a135abd9627e9a16f61ead4675840aae2df27eb (atomic ledger/results publication)
**Ledger generation:** 5134 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.8141 | 106.142 | 80.467 | +9.00% | +5.18% | 1.07x | 19.4 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | TRX/USD | 0.283881 | 59.047 | 44.596 | +0.32% | -0.11% | 5.56x | 0.0 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00825 | 58.814 | 49.295 | +3.25% | +1.10% | 1.40x | 24.2 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 4 | VVV/USD | 29.996 | 56.612 | 59.511 | +1.47% | -0.40% | 0.91x | 9.0 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | ONDO/USD | 0.15722 | 53.953 | 40.291 | +0.26% | -0.27% | 19.47x | 12.1 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7626 | 51.339 | 33.375 | +0.30% | +0.59% | 13.02x | 1.3 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 7 | JTO/USD | 0.15253 | 48.669 | 45.710 | +3.52% | +0.97% | 0.81x | 20.9 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | WEAK 44/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | XDC/USD | 0.02556 | 42.783 | 45.397 | +2.86% | +0.27% | 0.60x | 11.7 | 2026-12-23T09:14:40.318285+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 80.467 | 0.8141 | +5.18% | 1.07x |
| 2 | VVV/USD | 59.511 | 29.996 | -0.40% | 0.91x |
| 3 | MON/USD | 49.295 | 0.00825 | +1.10% | 1.40x |
| 4 | JTO/USD | 45.710 | 0.15253 | +0.97% | 0.81x |
| 5 | XDC/USD | 45.397 | 0.02556 | +0.27% | 0.60x |
| 6 | TRX/USD | 44.596 | 0.283881 | -0.11% | 5.56x |
| 7 | ONDO/USD | 40.291 | 0.15722 | -0.27% | 19.47x |
| 8 | TRUMP/USD | 33.375 | 0.7626 | +0.59% | 13.02x |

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

- Persisted scans: 5134; predictions: 49790; observations: 3100786.
- Matured sampled outcomes across 1/6/24/48h: 146273; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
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

**Writer:** 51294419653 · **Generation:** 5134 · **Legacy run:** 51294419653
**Main quote time:** 2026-12-23T09:14:46.097627+00:00 · **Legacy report time:** 2026-12-23T09:15:44.084232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.8141 | 106.14 | +5.18% | 1.07x | STRONG 90/100 | VERY_HIGH 78/100 | Watch |
| 2 | TRX/USD | 0.283881 | 59.05 | -0.11% | 5.56x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00825 | 58.81 | +1.10% | 1.40x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | VVV/USD ⭐ | 29.996 | 56.61 | -0.40% | 0.91x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | ONDO/USD | 0.15722 | 53.95 | -0.27% | 19.47x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.7626 | 51.34 | +0.59% | 13.02x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 7 | JTO/USD ⭐ | 0.15253 | 48.67 | +0.97% | 0.81x | MODERATE 54/100 | EXTREME 86/100 | Do nothing |
| 8 | XDC/USD | 0.02556 | 42.78 | +0.27% | 0.60x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.81879 | 87.86 | +4.42% | 1.17x | 40873 | STRONG 74/100 | VERY_HIGH 84/100 | Watch |
| 2 | JTO/USD ⭐ | 0.15253 | 66.61 | +0.45% | 1.68x | 2327 | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 3 | VVV/USD ⭐ | 29.996 | 57.36 | +0.09% | 1.81x | 8894 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7627 | 43.59 | +0.51% | 5.97x | 2745 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** DGAI/USD, VVV/USD, TRUMP/USD, JTO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

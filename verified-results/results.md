# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T13:16:45.459627+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50301963733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88ff4a7018eab0bb57ddd612441406364817d799 (atomic ledger/results publication)
**Ledger generation:** 4589 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.06 | 72.690 | 71.577 | +2.48% | -0.60% | 1.41x | 1.6 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 26.633 | 70.732 | 59.640 | +2.10% | +0.08% | 2.07x | 4.5 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 4.184 | 60.255 | 61.579 | +5.43% | -0.54% | 1.14x | 21.4 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10392 | 60.245 | 62.941 | +1.82% | -0.48% | 0.97x | 9.6 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.07549 | 57.596 | 61.098 | +3.14% | -0.42% | 0.86x | 1.3 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | AUD/USD | 0.64682 | 56.428 | 41.250 | +0.35% | +0.04% | 6.44x | 1.2 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002611 | 52.275 | 60.156 | +3.61% | -0.34% | 0.38x | 7.7 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.52571 | 50.563 | 58.046 | +1.03% | -0.32% | 0.41x | 3.1 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.2415 | 50.395 | 56.441 | +0.52% | -0.47% | 0.63x | 4.5 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.0081 | 49.721 | 56.230 | +1.63% | -0.49% | 0.60x | 12.4 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5595 | 45.967 | 55.987 | +0.27% | -0.21% | 0.10x | 1.8 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.280326 | 45.559 | 45.511 | +0.76% | -0.23% | 1.12x | 1.4 | 2026-12-18T13:16:38.760124+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 71.577 | 64.06 | -0.60% | 1.41x |
| 2 | ALGO/USD | 62.941 | 0.10392 | -0.48% | 0.97x |
| 3 | PIEVERSE/USD | 61.579 | 4.184 | -0.54% | 1.14x |
| 4 | CC/USD | 61.098 | 0.07549 | -0.42% | 0.86x |
| 5 | PUMP/USD | 60.156 | 0.002611 | -0.34% | 0.38x |
| 6 | VVV/USD | 59.640 | 26.633 | +0.08% | 2.07x |
| 7 | LINK/USD | 58.046 | 7.52571 | -0.32% | 0.41x |
| 8 | NEAR/USD | 56.441 | 2.2415 | -0.47% | 0.63x |
| 9 | MON/USD | 56.230 | 0.0081 | -0.49% | 0.60x |
| 10 | SUI/USD | 55.987 | 0.5595 | -0.21% | 0.10x |
| 11 | TRX/USD | 45.511 | 0.280326 | -0.23% | 1.12x |
| 12 | AUD/USD | 41.250 | 0.64682 | +0.04% | 6.44x |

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

- Persisted scans: 4589; predictions: 44937; observations: 2773323.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41219. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50301963733 · **Generation:** 4589 · **Legacy run:** 50301963733
**Main quote time:** 2026-12-18T13:16:45.459627+00:00 · **Legacy report time:** 2026-12-18T13:17:12.037341+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.06 | 72.69 | -0.60% | 1.41x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD ⭐ | 26.633 | 70.73 | +0.08% | 2.07x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | PIEVERSE/USD | 4.184 | 60.26 | -0.54% | 1.14x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 4 | ALGO/USD | 0.10392 | 60.25 | -0.48% | 0.97x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.07549 | 57.60 | -0.42% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | AUD/USD | 0.64682 | 56.43 | +0.04% | 6.44x | STRONG 73/100 | HIGH 55/100 | Watch |
| 7 | PUMP/USD | 0.002611 | 52.28 | -0.34% | 0.38x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LINK/USD | 7.52571 | 50.56 | -0.32% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NEAR/USD | 2.2415 | 50.40 | -0.47% | 0.63x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | MON/USD | 0.0081 | 49.72 | -0.49% | 0.60x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | SUI/USD | 0.5595 | 45.97 | -0.21% | 0.10x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.280326 | 45.56 | -0.23% | 1.12x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.605 | 68.20 | +0.08% | 2.07x | 7696 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

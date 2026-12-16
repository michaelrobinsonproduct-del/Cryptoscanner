# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T11:15:12.162320+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49782625535
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 64b101b2eefa178a41c530a8b1258962600fa655 (atomic ledger/results publication)
**Ledger generation:** 4374 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 152.5069 | 88.453 | 88.996 | +5.61% | +0.18% | 0.86x | 10.5 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 24.329 | 81.918 | 79.196 | +5.70% | +1.27% | 0.64x | 20.2 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8136 | 78.608 | 63.670 | +7.34% | -0.01% | 2.59x | 32.0 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.567e-06 | 78.464 | 61.776 | +3.18% | +0.34% | 2.71x | 8.4 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 64.28 | 72.277 | 78.835 | +3.63% | +0.23% | 0.23x | 3.1 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 55.27 | 70.935 | 59.841 | +0.82% | +0.14% | 2.04x | 1.8 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 6.98541 | 63.020 | 52.133 | +0.90% | +0.45% | 1.86x | 3.3 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 41.34 | 62.637 | 65.162 | +1.80% | +0.36% | 0.56x | 4.8 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1443 | 61.938 | 63.844 | +5.10% | +0.49% | 0.57x | 6.9 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TRX/USD | 0.281104 | 60.915 | 46.216 | +0.85% | -0.06% | 2.87x | 0.9 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0995 | 58.485 | 61.276 | +3.22% | +0.40% | 0.52x | 10.1 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5454 | 51.563 | 51.580 | +2.21% | +0.09% | 0.95x | 1.8 | 2026-12-16T11:15:03.864573+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 88.996 | 152.5069 | +0.18% | 0.86x |
| 2 | VVV/USD | 79.196 | 24.329 | +1.27% | 0.64x |
| 3 | HYPE/USD | 78.835 | 64.28 | +0.23% | 0.23x |
| 4 | LTC/USD | 65.162 | 41.34 | +0.36% | 0.56x |
| 5 | PONS/USD | 63.844 | 0.1443 | +0.49% | 0.57x |
| 6 | TRUMP/USD | 63.670 | 0.8136 | -0.01% | 2.59x |
| 7 | PEPE/USD | 61.776 | 3.567e-06 | +0.34% | 2.71x |
| 8 | ENA/USD | 61.276 | 0.0995 | +0.40% | 0.52x |
| 9 | SOL/USD | 59.841 | 55.27 | +0.14% | 2.04x |
| 10 | LINK/USD | 52.133 | 6.98541 | +0.45% | 1.86x |
| 11 | DOT/USD | 51.580 | 0.5454 | +0.09% | 0.95x |
| 12 | TRX/USD | 46.216 | 0.281104 | -0.06% | 2.87x |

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

- Persisted scans: 4374; predictions: 42382; observations: 2644428.
- Matured sampled outcomes across 1/6/24/48h: 124493; gap abstentions: 39719. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49782625535 · **Generation:** 4374 · **Legacy run:** 49782625535
**Main quote time:** 2026-12-16T11:15:12.162320+00:00 · **Legacy report time:** 2026-12-16T11:15:40.298391+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 152.5069 | 88.45 | +0.18% | 0.86x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 24.329 | 81.92 | +1.27% | 0.64x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRUMP/USD | 0.8136 | 78.61 | -0.01% | 2.59x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.567e-06 | 78.46 | +0.34% | 2.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD | 64.28 | 72.28 | +0.23% | 0.23x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 55.27 | 70.94 | +0.14% | 2.04x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD | 6.98541 | 63.02 | +0.45% | 1.86x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 41.34 | 62.64 | +0.36% | 0.56x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | PONS/USD | 0.1443 | 61.94 | +0.49% | 0.57x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 10 | TRX/USD | 0.281104 | 60.92 | -0.06% | 2.87x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | ENA/USD | 0.0995 | 58.49 | +0.40% | 0.52x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 12 | DOT/USD | 0.5454 | 51.56 | +0.09% | 0.95x | MODERATE 46/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.567e-06 | 76.27 | +0.34% | 2.71x | 4353 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

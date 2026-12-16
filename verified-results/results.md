# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:04:18.778096+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49801417339
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7026dbbb4d000334d21cfd0c4cafddc0f1f3336b (atomic ledger/results publication)
**Ledger generation:** 4383 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07621 | 96.245 | 66.667 | +4.57% | +2.92% | 10.64x | 9.2 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.635e-06 | 94.673 | 75.639 | +5.15% | +0.81% | 6.76x | 8.3 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.1005 | 78.332 | 64.385 | +4.25% | +0.30% | 2.24x | 19.9 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 150.5682 | 75.717 | 80.848 | +4.26% | +0.18% | 0.39x | 8.0 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.28 | 75.280 | 68.316 | +2.02% | -0.75% | 2.07x | 1.6 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8173 | 74.704 | 74.370 | +7.82% | +0.09% | 0.99x | 11.0 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | VVV/USD | 24.058 | 73.282 | 79.319 | +4.52% | -1.09% | 0.94x | 7.9 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | ZEC/USD | 619.89 | 69.848 | 55.454 | +0.47% | -0.12% | 8.11x | 5.7 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 55.18 | 53.709 | 58.691 | +0.66% | -0.20% | 0.60x | 1.8 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XMR/USD | 353.54 | 51.487 | 58.526 | +1.21% | -0.50% | 0.55x | 9.9 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LTC/USD | 40.86 | 49.012 | 56.861 | +0.62% | +0.05% | 0.19x | 4.9 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.594 | 47.850 | 52.051 | +1.89% | +0.20% | 0.48x | 3.6 | 2026-12-16T13:04:09.044405+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 80.848 | 150.5682 | +0.18% | 0.39x |
| 2 | VVV/USD | 79.319 | 24.058 | -1.09% | 0.94x |
| 3 | PEPE/USD | 75.639 | 3.635e-06 | +0.81% | 6.76x |
| 4 | TRUMP/USD | 74.370 | 0.8173 | +0.09% | 0.99x |
| 5 | HYPE/USD | 68.316 | 63.28 | -0.75% | 2.07x |
| 6 | CC/USD | 66.667 | 0.07621 | +2.92% | 10.64x |
| 7 | ENA/USD | 64.385 | 0.1005 | +0.30% | 2.24x |
| 8 | SOL/USD | 58.691 | 55.18 | -0.20% | 0.60x |
| 9 | XMR/USD | 58.526 | 353.54 | -0.50% | 0.55x |
| 10 | LTC/USD | 56.861 | 40.86 | +0.05% | 0.19x |
| 11 | ZEC/USD | 55.454 | 619.89 | -0.12% | 8.11x |
| 12 | AVAX/USD | 52.051 | 5.594 | +0.20% | 0.48x |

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

- Persisted scans: 4383; predictions: 42490; observations: 2649836.
- Matured sampled outcomes across 1/6/24/48h: 124877; gap abstentions: 39812. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49801417339 · **Generation:** 4383 · **Legacy run:** 49801417339
**Main quote time:** 2026-12-16T13:04:18.778096+00:00 · **Legacy report time:** 2026-12-16T13:04:54.326244+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07621 | 96.25 | +2.92% | 10.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.635e-06 | 94.67 | +0.81% | 6.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1005 | 78.33 | +0.30% | 2.24x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 4 | TAO/USD | 150.5682 | 75.72 | +0.18% | 0.39x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 63.28 | 75.28 | -0.75% | 2.07x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | TRUMP/USD | 0.8173 | 74.70 | +0.09% | 0.99x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 7 | VVV/USD | 24.058 | 73.28 | -1.09% | 0.94x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 8 | ZEC/USD | 619.89 | 69.85 | -0.12% | 8.11x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 55.18 | 53.71 | -0.20% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XMR/USD | 353.54 | 51.49 | -0.50% | 0.55x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LTC/USD | 40.86 | 49.01 | +0.05% | 0.19x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.594 | 47.85 | +0.20% | 0.48x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.635e-06 | 92.63 | +0.81% | 6.76x | 4262 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07629 | 91.57 | +2.92% | 10.64x | 6522 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1005 | 84.62 | +0.30% | 2.24x | 4739 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | BASED/USD | 0.05145 | 76.97 | +0.19% | 1.69x | 4940 | MODERATE 68/100 | HIGH 66/100 | Watch |

**Same-run overlap:** CC/USD, PEPE/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

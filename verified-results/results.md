# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T04:10:50.333605+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51505852832
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 97bfef89c6569d08c1c14493e2aa36e20acd7bd2 (atomic ledger/results publication)
**Ledger generation:** 5233 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.77722 | 59.298 | 57.410 | +0.38% | -0.02% | 1.20x | 0.5 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0499662 | 57.496 | 57.781 | +0.46% | +0.03% | 0.96x | 0.9 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 170.5346 | 54.219 | 60.242 | +1.05% | -0.18% | 0.49x | 4.2 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ONDO/USD | 0.16576 | 44.547 | 50.811 | +2.58% | +0.39% | 0.18x | 12.7 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.0802 | 43.842 | 44.807 | +1.52% | +0.67% | 0.57x | 2.5 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TRX/USD | 0.285095 | 38.322 | 41.977 | +0.27% | +0.09% | 0.59x | 0.0 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1747 | 32.608 | 40.900 | +3.93% | +0.29% | 0.03x | 34.5 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.3795 | 32.445 | 36.831 | +0.49% | -0.14% | 0.63x | 4.1 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00843 | 26.120 | 31.544 | +0.84% | -0.82% | 0.87x | 23.8 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | VIRTUAL/USD | 0.3119 | 23.517 | 32.093 | +0.61% | -0.35% | 0.32x | 9.6 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | LUNA/USD | 3.74e-05 | 20.842 | 17.863 | +0.56% | +0.00% | 1.30x | 34.8 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | USELESS/USD | 0.11684 | 20.538 | 28.753 | +0.65% | -0.54% | 0.45x | 22.3 | 2026-12-24T04:10:43.985016+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 60.242 | 170.5346 | -0.18% | 0.49x |
| 2 | XDG/USD | 57.781 | 0.0499662 | +0.03% | 0.96x |
| 3 | XRP/USD | 57.410 | 0.77722 | -0.02% | 1.20x |
| 4 | ONDO/USD | 50.811 | 0.16576 | +0.39% | 0.18x |
| 5 | CC/USD | 44.807 | 0.0802 | +0.67% | 0.57x |
| 6 | TRX/USD | 41.977 | 0.285095 | +0.09% | 0.59x |
| 7 | XTEN/USD | 40.900 | 0.1747 | +0.29% | 0.03x |
| 8 | UNI/USD | 36.831 | 4.3795 | -0.14% | 0.63x |
| 9 | VIRTUAL/USD | 32.093 | 0.3119 | -0.35% | 0.32x |
| 10 | MON/USD | 31.544 | 0.00843 | -0.82% | 0.87x |
| 11 | USELESS/USD | 28.753 | 0.11684 | -0.54% | 0.45x |
| 12 | LUNA/USD | 17.863 | 3.74e-05 | +0.00% | 1.30x |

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

- Persisted scans: 5233; predictions: 50538; observations: 3160312.
- Matured sampled outcomes across 1/6/24/48h: 149203; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1082 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51505852832 · **Generation:** 5233 · **Legacy run:** 51505852832
**Main quote time:** 2026-12-24T04:10:50.333605+00:00 · **Legacy report time:** 2026-12-24T04:11:34.113446+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.77722 | 59.30 | -0.02% | 1.20x | WEAK 40/100 | HIGH 68/100 | Watch |
| 2 | XDG/USD | 0.0499662 | 57.50 | +0.03% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 170.5346 | 54.22 | -0.18% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ONDO/USD | 0.16576 | 44.55 | +0.39% | 0.18x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.0802 | 43.84 | +0.67% | 0.57x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 6 | TRX/USD | 0.285095 | 38.32 | +0.09% | 0.59x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 7 | XTEN/USD | 0.1747 | 32.61 | +0.29% | 0.03x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 8 | UNI/USD | 4.3795 | 32.45 | -0.14% | 0.63x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | MON/USD | 0.00843 | 26.12 | -0.82% | 0.87x | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | VIRTUAL/USD | 0.3119 | 23.52 | -0.35% | 0.32x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | LUNA/USD | 3.74e-05 | 20.84 | +0.00% | 1.30x | WEAK 25/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | USELESS/USD | 0.11684 | 20.54 | -0.54% | 0.45x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AUD/USD | 0.65154 | 44.31 | +0.05% | 1.68x | 4309 | MODERATE 57/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

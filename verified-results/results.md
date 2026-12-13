# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T16:00:45.394657+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49130630265
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e465ffe4bba62190d5cd8e5a865d225a3c76c5b9 (atomic ledger/results publication)
**Ledger generation:** 4019 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.37 | 76.621 | 77.927 | +3.51% | -0.21% | 0.97x | 3.3 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 4.7667 | 70.016 | 70.396 | +11.68% | -0.24% | 1.08x | 14.5 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | UNI/USD | 3.9655 | 68.106 | 69.635 | +4.73% | -0.18% | 0.94x | 6.8 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5239 | 62.410 | 66.972 | +2.05% | -0.08% | 0.58x | 4.8 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 57.66 | 62.175 | 61.122 | +1.00% | +0.03% | 1.09x | 1.7 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZEC/USD | 728.54 | 61.971 | 67.412 | +2.04% | -0.15% | 0.53x | 3.7 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1479.46 | 59.727 | 65.508 | +1.51% | -0.21% | 0.53x | 0.1 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DOT/USD | 0.551 | 59.646 | 46.724 | +2.40% | -0.42% | 2.58x | 3.6 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.85557 | 59.407 | 59.660 | +3.58% | -0.24% | 1.09x | 20.1 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.78329 | 58.012 | 59.992 | +0.79% | +0.07% | 0.77x | 1.0 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.104 | 57.703 | 63.225 | +5.68% | -0.61% | 0.75x | 19.0 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | XBT/USD | 47816.4 | 53.683 | 58.132 | +0.45% | -0.14% | 0.63x | 0.0 | 2026-12-13T16:00:38.235142+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 77.927 | 61.37 | -0.21% | 0.97x |
| 2 | PIEVERSE/USD | 70.396 | 4.7667 | -0.24% | 1.08x |
| 3 | UNI/USD | 69.635 | 3.9655 | -0.18% | 0.94x |
| 4 | ZEC/USD | 67.412 | 728.54 | -0.15% | 0.53x |
| 5 | NEAR/USD | 66.972 | 2.5239 | -0.08% | 0.58x |
| 6 | ETH/USD | 65.508 | 1479.46 | -0.21% | 0.53x |
| 7 | LIGHTER/USD | 63.225 | 2.104 | -0.61% | 0.75x |
| 8 | SOL/USD | 61.122 | 57.66 | +0.03% | 1.09x |
| 9 | XRP/USD | 59.992 | 0.78329 | +0.07% | 0.77x |
| 10 | DGAI/USD | 59.660 | 0.85557 | -0.24% | 1.09x |
| 11 | XBT/USD | 58.132 | 47816.4 | -0.14% | 0.63x |
| 12 | DOT/USD | 46.724 | 0.551 | -0.42% | 2.58x |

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

- Persisted scans: 4019; predictions: 38456; observations: 2431794.
- Matured sampled outcomes across 1/6/24/48h: 112975; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 959 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49130630265 · **Generation:** 4019 · **Legacy run:** 49130630265
**Main quote time:** 2026-12-13T16:00:45.394657+00:00 · **Legacy report time:** 2026-12-13T16:01:30.437308+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.37 | 76.62 | -0.21% | 0.97x | WEAK 43/100 | HIGH 68/100 | Watch |
| 2 | PIEVERSE/USD | 4.7667 | 70.02 | -0.24% | 1.08x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 3 | UNI/USD | 3.9655 | 68.11 | -0.18% | 0.94x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD | 2.5239 | 62.41 | -0.08% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 57.66 | 62.17 | +0.03% | 1.09x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | ZEC/USD | 728.54 | 61.97 | -0.15% | 0.53x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD | 1479.46 | 59.73 | -0.21% | 0.53x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | DOT/USD | 0.551 | 59.65 | -0.42% | 2.58x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 9 | DGAI/USD | 0.85557 | 59.41 | -0.24% | 1.09x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | XRP/USD | 0.78329 | 58.01 | +0.07% | 0.77x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | LIGHTER/USD | 2.104 | 57.70 | -0.61% | 0.75x | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | XBT/USD | 47816.4 | 53.68 | -0.14% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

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

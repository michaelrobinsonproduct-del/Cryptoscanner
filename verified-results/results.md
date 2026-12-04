# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T21:15:59.265661+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47425806471
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 79dfd57a585e8357714539d27f20fc5552f1b01d (atomic ledger/results publication)
**Ledger generation:** 3044 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02552 | 73.765 | 77.352 | +6.33% | -0.31% | 0.80x | 15.7 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 962.11 | 69.749 | 67.399 | +1.99% | -1.10% | 1.78x | 3.1 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Watch | WATCH |
| 3 | PAXG/USD | 3755.39 | 68.108 | 62.915 | +1.26% | -0.10% | 1.57x | 0.2 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09496 | 58.131 | 56.581 | +1.05% | -0.23% | 1.27x | 11.6 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 34/100 | HIGH 67/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3757.3 | 51.238 | 54.581 | +1.35% | -0.11% | 0.72x | 0.3 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1211 | 32.255 | 40.642 | +0.92% | -1.30% | 0.81x | 16.5 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | VVV/USD | 22.752 | 30.066 | 40.529 | +0.37% | -0.81% | 0.36x | 24.6 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 10/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XPL/USD | 0.04592 | 27.579 | 33.843 | +0.46% | +0.00% | 0.37x | 4.4 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 9 | WIF/USD | 0.1359 | 24.585 | 33.130 | +0.67% | -0.66% | 0.47x | 7.4 | 2026-12-04T21:15:54.756283+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 77.352 | 0.02552 | -0.31% | 0.80x |
| 2 | ZEC/USD | 67.399 | 962.11 | -1.10% | 1.78x |
| 3 | PAXG/USD | 62.915 | 3755.39 | -0.10% | 1.57x |
| 4 | ALGO/USD | 56.581 | 0.09496 | -0.23% | 1.27x |
| 5 | XAUT/USD | 54.581 | 3757.3 | -0.11% | 0.72x |
| 6 | ARB/USD | 40.642 | 0.1211 | -1.30% | 0.81x |
| 7 | VVV/USD | 40.529 | 22.752 | -0.81% | 0.36x |
| 8 | XPL/USD | 33.843 | 0.04592 | +0.00% | 0.37x |
| 9 | WIF/USD | 33.130 | 0.1359 | -0.66% | 0.47x |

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

- Persisted scans: 3044; predictions: 27692; observations: 1846178.
- Matured sampled outcomes across 1/6/24/48h: 76443; gap abstentions: 30486. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47425806471 · **Generation:** 3044 · **Legacy run:** 47425806471
**Main quote time:** 2026-12-04T21:15:59.265661+00:00 · **Legacy report time:** 2026-12-04T21:16:28.424422+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02552 | 73.77 | -0.31% | 0.80x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD | 962.11 | 69.75 | -1.10% | 1.78x | MODERATE 55/100 | HIGH 65/100 | Watch |
| 3 | PAXG/USD | 3755.39 | 68.11 | -0.10% | 1.57x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.09496 | 58.13 | -0.23% | 1.27x | WEAK 34/100 | HIGH 67/100 | Do nothing |
| 5 | XAUT/USD | 3757.3 | 51.24 | -0.11% | 0.72x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ARB/USD | 0.1211 | 32.26 | -1.30% | 0.81x | WEAK 16/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | VVV/USD | 22.752 | 30.07 | -0.81% | 0.36x | WEAK 10/100 | EXTREME 88/100 | Do nothing |
| 8 | XPL/USD | 0.04592 | 27.58 | +0.00% | 0.37x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 9 | WIF/USD | 0.1359 | 24.59 | -0.66% | 0.47x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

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

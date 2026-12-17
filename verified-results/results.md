# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T00:45:29.157874+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49943377566
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cb51b29ab1c318eaedea0a93c0466936f434c200 (atomic ledger/results publication)
**Ledger generation:** 4439 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 44423.3 | 79.768 | 62.030 | +1.01% | +0.55% | 2.94x | 0.0 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1372.1 | 78.651 | 61.045 | +0.98% | +0.52% | 3.76x | 1.6 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 54.46 | 75.211 | 58.089 | +0.57% | +0.42% | 3.90x | 1.8 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.689e-06 | 74.551 | 54.200 | +1.54% | +1.07% | 11.10x | 5.4 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | AVAX/USD | 5.779 | 73.378 | 50.117 | +1.69% | +1.65% | 3.79x | 5.2 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 64.61 | 69.486 | 66.014 | +1.68% | +0.94% | 0.88x | 1.5 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | VVV/USD | 25.118 | 68.561 | 58.437 | +1.59% | +0.41% | 1.81x | 4.0 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5291 | 67.264 | 48.455 | +0.42% | +0.76% | 6.22x | 3.8 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 9 | AAVE/USD | 87.46 | 63.727 | 46.705 | +1.34% | +1.20% | 2.10x | 4.6 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 6.99118 | 62.097 | 43.946 | +0.51% | +0.65% | 2.49x | 3.7 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XMR/USD | 345.12 | 60.883 | 55.654 | +0.45% | +0.90% | 1.07x | 4.9 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 431.88 | 52.386 | 37.015 | +0.33% | +0.48% | 2.30x | 2.8 | 2026-12-17T00:45:20.797946+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.014 | 64.61 | +0.94% | 0.88x |
| 2 | XBT/USD | 62.030 | 44423.3 | +0.55% | 2.94x |
| 3 | ETH/USD | 61.045 | 1372.1 | +0.52% | 3.76x |
| 4 | VVV/USD | 58.437 | 25.118 | +0.41% | 1.81x |
| 5 | SOL/USD | 58.089 | 54.46 | +0.42% | 3.90x |
| 6 | XMR/USD | 55.654 | 345.12 | +0.90% | 1.07x |
| 7 | PEPE/USD | 54.200 | 3.689e-06 | +1.07% | 11.10x |
| 8 | AVAX/USD | 50.117 | 5.779 | +1.65% | 3.79x |
| 9 | SUI/USD | 48.455 | 0.5291 | +0.76% | 6.22x |
| 10 | AAVE/USD | 46.705 | 87.46 | +1.20% | 2.10x |
| 11 | LINK/USD | 43.946 | 6.99118 | +0.65% | 2.49x |
| 12 | BNB/USD | 37.015 | 431.88 | +0.48% | 2.30x |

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

- Persisted scans: 4439; predictions: 43140; observations: 2683492.
- Matured sampled outcomes across 1/6/24/48h: 127075; gap abstentions: 40496. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49943377566 · **Generation:** 4439 · **Legacy run:** 49943377566
**Main quote time:** 2026-12-17T00:45:29.157874+00:00 · **Legacy report time:** 2026-12-17T00:46:02.862822+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 44423.3 | 79.77 | +0.55% | 2.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1372.1 | 78.65 | +0.52% | 3.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 54.46 | 75.21 | +0.42% | 3.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.689e-06 | 74.55 | +1.07% | 11.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | AVAX/USD ⭐ | 5.779 | 73.38 | +1.65% | 3.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD | 64.61 | 69.49 | +0.94% | 0.88x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | VVV/USD ⭐ | 25.118 | 68.56 | +0.41% | 1.81x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.5291 | 67.26 | +0.76% | 6.22x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | AAVE/USD ⭐ | 87.46 | 63.73 | +1.20% | 2.10x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD | 6.99118 | 62.10 | +0.65% | 2.49x | STRONG 86/100 | HIGH 55/100 | Watch |
| 11 | XMR/USD | 345.12 | 60.88 | +0.90% | 1.07x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD | 431.88 | 52.39 | +0.48% | 2.30x | STRONG 81/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 44441.9 | 73.92 | +0.55% | 2.94x | 205900 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1372.42 | 70.96 | +0.52% | 3.76x | 52441 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AVAX/USD ⭐ | 5.779 | 69.84 | +1.65% | 3.79x | 4116 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.683e-06 | 69.03 | +1.07% | 11.10x | 4957 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD | 0.73504 | 63.60 | +0.47% | 2.94x | 26568 | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 54.48 | 61.24 | +0.42% | 3.90x | 29536 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | VVV/USD ⭐ | 25.118 | 57.14 | +0.41% | 1.81x | 11043 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD | 151.8085 | 55.90 | +0.44% | 4.45x | 8174 | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | AAVE/USD ⭐ | 87.46 | 55.46 | +1.20% | 2.10x | 4519 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | SUI/USD ⭐ | 0.5291 | 55.18 | +0.76% | 6.22x | 7222 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | SENT/USD | 0.027612 | 54.46 | +0.34% | 1.49x | 3288 | MODERATE 67/100 | HIGH 66/100 | Watch |
| 12 | XDG/USD | 0.0442318 | 51.16 | +0.43% | 1.24x | 8179 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, SOL/USD, PEPE/USD, AVAX/USD, VVV/USD, SUI/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

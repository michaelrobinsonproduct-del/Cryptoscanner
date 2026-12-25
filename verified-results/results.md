# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T06:56:26.036954+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51742443914
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 68233aa75c9e515518b8bec2695f2dc80dd3d1ee (atomic ledger/results publication)
**Ledger generation:** 5353 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1342 | 84.325 | 69.464 | +2.60% | +0.00% | 2.49x | 7.5 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03833 | 78.735 | 86.947 | +5.56% | -0.60% | 0.48x | 2.6 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ETH/USD | 1572.81 | 75.512 | 60.531 | +0.79% | -0.00% | 11.32x | 0.1 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.81731 | 74.944 | 60.689 | +0.85% | -0.15% | 4.41x | 0.5 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49718.1 | 72.240 | 62.606 | +1.09% | +0.04% | 1.94x | 0.0 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.71 | 58.331 | 60.138 | +0.85% | -0.13% | 0.88x | 1.6 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0504029 | 58.090 | 57.692 | +0.45% | -0.21% | 1.15x | 1.0 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | BNB/USD | 467.96 | 56.694 | 41.812 | +0.98% | -0.02% | 3.69x | 2.1 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XLM/USD | 0.120928 | 55.352 | 56.248 | +0.89% | -0.14% | 0.98x | 0.8 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XMR/USD | 385.85 | 55.255 | 57.691 | +0.44% | -0.19% | 0.85x | 0.8 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2515 | 53.385 | 54.678 | +0.30% | -0.46% | 1.10x | 4.9 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ZEC/USD | 812.76 | 51.072 | 57.991 | +0.57% | -0.03% | 0.32x | 2.0 | 2026-12-25T06:56:19.366620+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.947 | 0.03833 | -0.60% | 0.48x |
| 2 | ENA/USD | 69.464 | 0.1342 | +0.00% | 2.49x |
| 3 | XBT/USD | 62.606 | 49718.1 | +0.04% | 1.94x |
| 4 | XRP/USD | 60.689 | 0.81731 | -0.15% | 4.41x |
| 5 | ETH/USD | 60.531 | 1572.81 | -0.00% | 11.32x |
| 6 | SOL/USD | 60.138 | 61.71 | -0.13% | 0.88x |
| 7 | ZEC/USD | 57.991 | 812.76 | -0.03% | 0.32x |
| 8 | XDG/USD | 57.692 | 0.0504029 | -0.21% | 1.15x |
| 9 | XMR/USD | 57.691 | 385.85 | -0.19% | 0.85x |
| 10 | XLM/USD | 56.248 | 0.120928 | -0.14% | 0.98x |
| 11 | NEAR/USD | 54.678 | 2.2515 | -0.46% | 1.10x |
| 12 | BNB/USD | 41.812 | 467.96 | -0.02% | 3.69x |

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

- Persisted scans: 5353; predictions: 51934; observations: 3232669.
- Matured sampled outcomes across 1/6/24/48h: 154439; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51742443914 · **Generation:** 5353 · **Legacy run:** 51742443914
**Main quote time:** 2026-12-25T06:56:26.036954+00:00 · **Legacy report time:** 2026-12-25T06:56:52.504681+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1342 | 84.33 | +0.00% | 2.49x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.03833 | 78.74 | -0.60% | 0.48x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | ETH/USD | 1572.81 | 75.51 | -0.00% | 11.32x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.81731 | 74.94 | -0.15% | 4.41x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 49718.1 | 72.24 | +0.04% | 1.94x | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 61.71 | 58.33 | -0.13% | 0.88x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | XDG/USD | 0.0504029 | 58.09 | -0.21% | 1.15x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | BNB/USD | 467.96 | 56.69 | -0.02% | 3.69x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | XLM/USD | 0.120928 | 55.35 | -0.14% | 0.98x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | XMR/USD | 385.85 | 55.26 | -0.19% | 0.85x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | NEAR/USD | 2.2515 | 53.39 | -0.46% | 1.10x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | ZEC/USD | 812.76 | 51.07 | -0.03% | 0.32x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5603 | 85.98 | +2.55% | 1.51x | 6943 | STRONG 88/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

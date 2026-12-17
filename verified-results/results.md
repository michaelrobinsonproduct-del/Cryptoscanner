# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T04:11:04.926529+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49972726081
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 863e998dafd2f091222840a26727b91cbab631b2 (atomic ledger/results publication)
**Ledger generation:** 4455 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 359.12 | 95.935 | 78.251 | +4.52% | +0.54% | 6.27x | 10.9 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 66.49 | 87.234 | 85.995 | +4.64% | +0.23% | 1.01x | 3.0 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 55.4 | 81.515 | 70.256 | +2.31% | +0.04% | 2.11x | 1.8 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74373 | 80.428 | 65.105 | +1.50% | +0.06% | 3.16x | 0.8 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.06719 | 77.762 | 77.302 | +6.91% | +0.09% | 1.00x | 14.9 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.044849 | 71.772 | 56.627 | +1.87% | +0.03% | 5.15x | 0.6 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 7.25975 | 69.320 | 78.183 | +4.37% | +0.13% | 0.05x | 7.9 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.76e-06 | 69.301 | 73.615 | +3.50% | +0.11% | 0.52x | 2.7 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 44986.6 | 68.137 | 69.618 | +2.29% | -0.07% | 0.89x | 2.8 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1394.42 | 67.615 | 72.448 | +2.62% | -0.07% | 0.55x | 1.8 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.506 | 65.791 | 71.182 | +7.97% | +0.24% | 0.34x | 15.9 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.002541 | 62.870 | 66.150 | +4.91% | +0.83% | 0.26x | 11.8 | 2026-12-17T04:10:58.686397+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.995 | 66.49 | +0.23% | 1.01x |
| 2 | XMR/USD | 78.251 | 359.12 | +0.54% | 6.27x |
| 3 | LINK/USD | 78.183 | 7.25975 | +0.13% | 0.05x |
| 4 | FARTCOIN/USD | 77.302 | 0.06719 | +0.09% | 1.00x |
| 5 | PEPE/USD | 73.615 | 3.76e-06 | +0.11% | 0.52x |
| 6 | ETH/USD | 72.448 | 1394.42 | -0.07% | 0.55x |
| 7 | LIGHTER/USD | 71.182 | 2.506 | +0.24% | 0.34x |
| 8 | SOL/USD | 70.256 | 55.4 | +0.04% | 2.11x |
| 9 | XBT/USD | 69.618 | 44986.6 | -0.07% | 0.89x |
| 10 | PUMP/USD | 66.150 | 0.002541 | +0.83% | 0.26x |
| 11 | XRP/USD | 65.105 | 0.74373 | +0.06% | 3.16x |
| 12 | XDG/USD | 56.627 | 0.044849 | +0.03% | 5.15x |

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

- Persisted scans: 4455; predictions: 43332; observations: 2693108.
- Matured sampled outcomes across 1/6/24/48h: 127684; gap abstentions: 40675. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49972726081 · **Generation:** 4455 · **Legacy run:** 49972726081
**Main quote time:** 2026-12-17T04:11:04.926529+00:00 · **Legacy report time:** 2026-12-17T04:11:39.277086+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 359.12 | 95.94 | +0.54% | 6.27x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 66.49 | 87.23 | +0.23% | 1.01x | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD | 55.4 | 81.51 | +0.04% | 2.11x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.74373 | 80.43 | +0.06% | 3.16x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | FARTCOIN/USD ⭐ | 0.06719 | 77.76 | +0.09% | 1.00x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD | 0.044849 | 71.77 | +0.03% | 5.15x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD | 7.25975 | 69.32 | +0.13% | 0.05x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.76e-06 | 69.30 | +0.11% | 0.52x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 44986.6 | 68.14 | -0.07% | 0.89x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1394.42 | 67.62 | -0.07% | 0.55x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | LIGHTER/USD | 2.506 | 65.79 | +0.24% | 0.34x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 12 | PUMP/USD | 0.002541 | 62.87 | +0.83% | 0.26x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.49 | 94.71 | +0.23% | 1.01x | 16476 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 359.95 | 92.93 | +0.54% | 6.27x | 10037 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD | 0.0335 | 78.86 | +0.42% | 2.39x | 21818 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.74379 | 77.77 | +0.06% | 3.16x | 26601 | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | FARTCOIN/USD ⭐ | 0.06719 | 76.12 | +0.09% | 1.00x | 3981 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XMR/USD, HYPE/USD, XRP/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

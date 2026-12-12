# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T02:00:02.257601+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48915847218
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5374c54f3daf3e72896293ffd11c97be0176d04c (atomic ledger/results publication)
**Ledger generation:** 3854 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 722.1 | 76.444 | 59.345 | +0.72% | +0.42% | 5.17x | 1.4 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1455.74 | 73.381 | 58.319 | +0.48% | +0.01% | 2.82x | 0.1 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 47413.3 | 64.094 | 62.158 | +1.02% | +0.06% | 1.16x | 0.0 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.77771 | 58.437 | 58.081 | +0.47% | +0.12% | 0.98x | 0.4 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 57.54 | 57.316 | 57.185 | +0.44% | +0.00% | 1.01x | 1.7 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.737 | 56.757 | 41.495 | +1.00% | +0.05% | 3.42x | 3.5 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 1.901 | 51.933 | 35.350 | +1.22% | +0.32% | 2.53x | 10.5 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0475068 | 47.519 | 51.674 | +0.48% | -0.02% | 0.59x | 0.2 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SYRUP/USD | 0.06978 | 44.107 | 47.512 | +3.96% | +0.90% | 0.21x | 23.0 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | WEAK 42/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.268624 | 41.242 | 45.384 | +0.36% | +0.12% | 0.52x | 0.0 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 341.06 | 34.314 | 38.845 | +0.88% | +0.22% | 0.44x | 44.6 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | WEAK 32/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.06979 | 29.463 | 32.720 | +0.53% | +0.61% | 0.37x | 8.6 | 2026-12-12T01:59:54.454816+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.158 | 47413.3 | +0.06% | 1.16x |
| 2 | ZEC/USD | 59.345 | 722.1 | +0.42% | 5.17x |
| 3 | ETH/USD | 58.319 | 1455.74 | +0.01% | 2.82x |
| 4 | XRP/USD | 58.081 | 0.77771 | +0.12% | 0.98x |
| 5 | SOL/USD | 57.185 | 57.54 | +0.00% | 1.01x |
| 6 | XDG/USD | 51.674 | 0.0475068 | -0.02% | 0.59x |
| 7 | SYRUP/USD | 47.512 | 0.06978 | +0.90% | 0.21x |
| 8 | TRX/USD | 45.384 | 0.268624 | +0.12% | 0.52x |
| 9 | AVAX/USD | 41.495 | 5.737 | +0.05% | 3.42x |
| 10 | XMR/USD | 38.845 | 341.06 | +0.22% | 0.44x |
| 11 | LIGHTER/USD | 35.350 | 1.901 | +0.32% | 2.53x |
| 12 | CC/USD | 32.720 | 0.06979 | +0.61% | 0.37x |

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

- Persisted scans: 3854; predictions: 36488; observations: 2332539.
- Matured sampled outcomes across 1/6/24/48h: 105108; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 764 (sampled only; not a success-rate estimate).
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

**Writer:** 48915847218 · **Generation:** 3854 · **Legacy run:** 48915847218
**Main quote time:** 2026-12-12T02:00:02.257601+00:00 · **Legacy report time:** 2026-12-12T02:00:42.289380+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 722.1 | 76.44 | +0.42% | 5.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1455.74 | 73.38 | +0.01% | 2.82x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 47413.3 | 64.09 | +0.06% | 1.16x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.77771 | 58.44 | +0.12% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 57.54 | 57.32 | +0.00% | 1.01x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | AVAX/USD | 5.737 | 56.76 | +0.05% | 3.42x | STRONG 73/100 | HIGH 60/100 | Watch |
| 7 | LIGHTER/USD | 1.901 | 51.93 | +0.32% | 2.53x | STRONG 76/100 | HIGH 66/100 | Watch |
| 8 | XDG/USD | 0.0475068 | 47.52 | -0.02% | 0.59x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SYRUP/USD | 0.06978 | 44.11 | +0.90% | 0.21x | WEAK 42/100 | EXTREME 94/100 | Do nothing |
| 10 | TRX/USD | 0.268624 | 41.24 | +0.12% | 0.52x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 341.06 | 34.31 | +0.22% | 0.44x | WEAK 32/100 | EXTREME 92/100 | Do nothing |
| 12 | CC/USD | 0.06979 | 29.46 | +0.61% | 0.37x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47535.9 | 67.98 | +0.12% | 1.06x | 163022 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 722.58 | 65.25 | +0.45% | 4.70x | 26614 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

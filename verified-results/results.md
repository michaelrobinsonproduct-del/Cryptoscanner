# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T20:11:49.418344+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49892305981
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05d93e65e7c072b6fc3f989119355d501e4e28d7 (atomic ledger/results publication)
**Ledger generation:** 4418 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.0644 | 93.364 | 83.101 | +4.61% | +0.53% | 1.76x | 8.3 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 637.75 | 90.664 | 75.560 | +3.36% | +1.11% | 1.95x | 6.0 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FARTCOIN/USD | 0.06224 | 90.488 | 75.085 | +7.02% | +0.08% | 5.97x | 14.5 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 25 | 89.686 | 89.565 | +8.61% | -0.14% | 1.08x | 10.4 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025119 | 84.548 | 69.627 | +10.77% | -0.02% | 3.42x | 12.7 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | ENA/USD | 0.101 | 77.828 | 74.112 | +4.77% | +0.50% | 1.12x | 9.9 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.589 | 67.398 | 50.152 | +1.80% | +0.45% | 5.63x | 5.4 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZRO/USD | 0.645 | 66.234 | 65.618 | +6.97% | +0.31% | 0.91x | 31.1 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | HYPE/USD | 63.17 | 66.172 | 67.073 | +1.84% | -0.06% | 0.94x | 1.6 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.59e-06 | 62.789 | 67.996 | +3.85% | -0.03% | 0.49x | 5.6 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LTC/USD | 41.21 | 59.592 | 62.918 | +1.48% | +0.61% | 0.36x | 4.8 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | POL/USD | 0.0574 | 57.513 | 41.376 | +1.31% | +0.23% | 3.10x | 1.7 | 2026-12-16T20:11:42.700696+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 89.565 | 25 | -0.14% | 1.08x |
| 2 | TAO/USD | 83.101 | 151.0644 | +0.53% | 1.76x |
| 3 | ZEC/USD | 75.560 | 637.75 | +1.11% | 1.95x |
| 4 | FARTCOIN/USD | 75.085 | 0.06224 | +0.08% | 5.97x |
| 5 | ENA/USD | 74.112 | 0.101 | +0.50% | 1.12x |
| 6 | SENT/USD | 69.627 | 0.025119 | -0.02% | 3.42x |
| 7 | PEPE/USD | 67.996 | 3.59e-06 | -0.03% | 0.49x |
| 8 | HYPE/USD | 67.073 | 63.17 | -0.06% | 0.94x |
| 9 | ZRO/USD | 65.618 | 0.645 | +0.31% | 0.91x |
| 10 | LTC/USD | 62.918 | 41.21 | +0.61% | 0.36x |
| 11 | AVAX/USD | 50.152 | 5.589 | +0.45% | 5.63x |
| 12 | POL/USD | 41.376 | 0.0574 | +0.23% | 3.10x |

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

- Persisted scans: 4418; predictions: 42901; observations: 2670871.
- Matured sampled outcomes across 1/6/24/48h: 126248; gap abstentions: 40308. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49892305981 · **Generation:** 4418 · **Legacy run:** 49892305981
**Main quote time:** 2026-12-16T20:11:49.418344+00:00 · **Legacy report time:** 2026-12-16T20:12:27.099568+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.0644 | 93.36 | +0.53% | 1.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 637.75 | 90.66 | +1.11% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06224 | 90.49 | +0.08% | 5.97x | STRONG 95/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 25 | 89.69 | -0.14% | 1.08x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 5 | SENT/USD | 0.025119 | 84.55 | -0.02% | 3.42x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 6 | ENA/USD ⭐ | 0.101 | 77.83 | +0.50% | 1.12x | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | AVAX/USD | 5.589 | 67.40 | +0.45% | 5.63x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | ZRO/USD | 0.645 | 66.23 | +0.31% | 0.91x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 9 | HYPE/USD | 63.17 | 66.17 | -0.06% | 0.94x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD | 3.59e-06 | 62.79 | -0.03% | 0.49x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | LTC/USD | 41.21 | 59.59 | +0.61% | 0.36x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | POL/USD | 0.0574 | 57.51 | +0.23% | 3.10x | STRONG 84/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.2278 | 89.63 | +0.53% | 1.76x | 8050 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 637 | 85.19 | +1.11% | 1.95x | 26164 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06219 | 82.64 | +0.08% | 5.97x | 3167 | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD ⭐ | 0.101 | 81.38 | +0.50% | 1.12x | 5173 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, ZEC/USD, FARTCOIN/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T20:50:25.107562+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51433982871
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed9e67a88dafd1c62a503fcd76166f7323e999fa (atomic ledger/results publication)
**Ledger generation:** 5194 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.745 | 107.345 | 92.669 | +7.38% | +1.22% | 1.86x | 7.2 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.2173 | 86.286 | 69.141 | +9.17% | +0.43% | 3.08x | 16.4 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002764 | 82.471 | 73.297 | +5.22% | +0.51% | 1.66x | 14.5 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.127 | 69.127 | 74.800 | +4.44% | +0.32% | 0.27x | 7.9 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 169.1264 | 65.062 | 60.904 | +1.08% | +0.93% | 0.95x | 3.4 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.16218 | 56.298 | 58.853 | +3.42% | +0.83% | 0.33x | 12.9 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | VIRTUAL/USD | 0.3092 | 53.469 | 52.586 | +4.57% | +1.14% | 0.52x | 22.7 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | SKY/USD | 0.04477 | 28.403 | 32.017 | +0.36% | -0.40% | 0.84x | 11.2 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.1346 | 26.543 | 25.831 | +0.30% | +0.75% | 0.70x | 14.9 | 2026-12-23T20:50:16.448352+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.669 | 31.745 | +1.22% | 1.86x |
| 2 | ENA/USD | 74.800 | 0.127 | +0.32% | 0.27x |
| 3 | PUMP/USD | 73.297 | 0.002764 | +0.51% | 1.66x |
| 4 | RIVER/USD | 69.141 | 1.2173 | +0.43% | 3.08x |
| 5 | TAO/USD | 60.904 | 169.1264 | +0.93% | 0.95x |
| 6 | ONDO/USD | 58.853 | 0.16218 | +0.83% | 0.33x |
| 7 | VIRTUAL/USD | 52.586 | 0.3092 | +1.14% | 0.52x |
| 8 | SKY/USD | 32.017 | 0.04477 | -0.40% | 0.84x |
| 9 | PONS/USD | 25.831 | 0.1346 | +0.75% | 0.70x |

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

- Persisted scans: 5194; predictions: 50180; observations: 3136846.
- Matured sampled outcomes across 1/6/24/48h: 147972; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51433982871 · **Generation:** 5194 · **Legacy run:** 51433982871
**Main quote time:** 2026-12-23T20:50:25.107562+00:00 · **Legacy report time:** 2026-12-23T20:51:22.460706+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.745 | 107.35 | +1.22% | 1.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.2173 | 86.29 | +0.43% | 3.08x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002764 | 82.47 | +0.51% | 1.66x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD | 0.127 | 69.13 | +0.32% | 0.27x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 169.1264 | 65.06 | +0.93% | 0.95x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | ONDO/USD | 0.16218 | 56.30 | +0.83% | 0.33x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 7 | VIRTUAL/USD | 0.3092 | 53.47 | +1.14% | 0.52x | MODERATE 47/100 | EXTREME 87/100 | Do nothing |
| 8 | SKY/USD | 0.04477 | 28.40 | -0.40% | 0.84x | WEAK 14/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | PONS/USD | 0.1346 | 26.54 | +0.75% | 0.70x | WEAK 38/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.638 | 89.76 | +1.22% | 1.86x | 8993 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002764 | 83.14 | +0.51% | 1.66x | 6725 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD ⭐ | 1.2173 | 80.70 | +0.43% | 3.08x | 3038 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** VVV/USD, RIVER/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

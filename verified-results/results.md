# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T00:53:08.145197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51475821342
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 927feb792df5f6d04d733b3fe5cda761ba4f9cc1 (atomic ledger/results publication)
**Ledger generation:** 5215 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02292 | 45.753 | 29.001 | +0.53% | +0.35% | 16.80x | 13.1 | 2026-12-24T00:53:04.407310+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 2 | Q/USD | 0.026284 | 44.767 | 34.028 | +2.08% | +1.23% | 1.46x | 24.0 | 2026-12-24T00:53:04.407310+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.441 | 36.042 | 37.022 | +0.61% | -0.16% | 0.98x | 7.0 | 2026-12-24T00:53:04.407310+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEARL/USD | 37.022 | 1.441 | -0.16% | 0.98x |
| 2 | Q/USD | 34.028 | 0.026284 | +1.23% | 1.46x |
| 3 | KAS/USD | 29.001 | 0.02292 | +0.35% | 16.80x |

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

- Persisted scans: 5215; predictions: 50376; observations: 3149476.
- Matured sampled outcomes across 1/6/24/48h: 148726; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1074 (sampled only; not a success-rate estimate).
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

**Writer:** 51475821342 · **Generation:** 5215 · **Legacy run:** 51475821342
**Main quote time:** 2026-12-24T00:53:08.145197+00:00 · **Legacy report time:** 2026-12-24T00:54:09.998773+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02292 | 45.75 | +0.35% | 16.80x | STRONG 83/100 | HIGH 66/100 | Consider small entry |
| 2 | Q/USD | 0.026284 | 44.77 | +1.23% | 1.46x | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 3 | PEARL/USD | 1.441 | 36.04 | -0.16% | 0.98x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 68.33 | 61.56 | +0.32% | 26.60x | 12970 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02297 | 33.62 | +0.35% | 16.80x | 1739 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |
| 3 | FIGHT/USD | 0.02371 | 31.28 | +1.26% | 1.05x | 1521 | WEAK 36/100 | EXTREME 89/100 | Do nothing |
| 4 | XCN/USD | 0.002513 | 15.39 | +0.16% | 1.15x | 1449 | WEAK 23/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

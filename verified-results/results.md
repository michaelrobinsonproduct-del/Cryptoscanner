# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T03:02:37.372256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50572769361
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1bcc4478954f1676f54eb7d877e9e80f68fcb2eb (atomic ledger/results publication)
**Ledger generation:** 4742 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.481 | 82.103 | 65.407 | +3.17% | +0.34% | 9.31x | 9.2 | 2026-12-20T03:02:33.068149+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ARB/USD | 0.1141 | 58.662 | 49.438 | +3.45% | +1.24% | 1.30x | 17.6 | 2026-12-20T03:02:33.068149+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4716 | 32.263 | 31.549 | +0.62% | +0.54% | 0.80x | 18.4 | 2026-12-20T03:02:33.068149+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | CAP/USD | 0.091983 | 17.792 | 27.390 | +0.35% | -0.20% | 0.14x | 15.3 | 2026-12-20T03:02:33.068149+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.407 | 29.481 | +0.34% | 9.31x |
| 2 | ARB/USD | 49.438 | 0.1141 | +1.24% | 1.30x |
| 3 | PEARL/USD | 31.549 | 1.4716 | +0.54% | 0.80x |
| 4 | CAP/USD | 27.390 | 0.091983 | -0.20% | 0.14x |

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

- Persisted scans: 4742; predictions: 46697; observations: 2865395.
- Matured sampled outcomes across 1/6/24/48h: 137775; gap abstentions: 45254. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50572769361 · **Generation:** 4742 · **Legacy run:** 50572769361
**Main quote time:** 2026-12-20T03:02:37.372256+00:00 · **Legacy report time:** 2026-12-20T03:03:14.421300+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.481 | 82.10 | +0.34% | 9.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1141 | 58.66 | +1.24% | 1.30x | STRONG 79/100 | HIGH 66/100 | Watch |
| 3 | PEARL/USD | 1.4716 | 32.26 | +0.54% | 0.80x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 4 | CAP/USD | 0.091983 | 17.79 | -0.20% | 0.14x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.481 | 79.73 | +0.34% | 9.31x | 7575 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1141 | 63.19 | +1.24% | 1.30x | 1733 | STRONG 82/100 | HIGH 66/100 | Watch |
| 3 | GALA/USD | 0.001001 | 43.26 | +1.21% | 1.92x | 1475 | MODERATE 52/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** VVV/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

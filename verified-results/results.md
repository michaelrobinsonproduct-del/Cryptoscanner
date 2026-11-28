# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:53:07.370391+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46198568369
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b17f2e2772c6c6c660b303f4ffa5dd6c913f7bc8 (atomic ledger/results publication)
**Ledger generation:** 2217 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 431.01 | 83.359 | 82.537 | +5.83% | +0.10% | 1.03x | 26.5 | 2026-11-28T22:53:02.244514+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05237 | 78.519 | 77.794 | +4.24% | +0.10% | 1.02x | 7.6 | 2026-11-28T22:53:02.244514+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024989 | 57.517 | 65.020 | +5.38% | -0.10% | 0.30x | 8.0 | 2026-11-28T22:53:02.244514+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | BCH/USD | 211.31 | 43.990 | 48.261 | +2.08% | -0.38% | 0.76x | 5.2 | 2026-11-28T22:53:02.244514+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | VVV/USD | 25.981 | 38.298 | 40.767 | +0.90% | -0.49% | 1.00x | 8.8 | 2026-11-28T22:53:02.244514+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 82.537 | 431.01 | +0.10% | 1.03x |
| 2 | NIGHT/USD | 77.794 | 0.05237 | +0.10% | 1.02x |
| 3 | SENT/USD | 65.020 | 0.024989 | -0.10% | 0.30x |
| 4 | BCH/USD | 48.261 | 211.31 | -0.38% | 0.76x |
| 5 | VVV/USD | 40.767 | 25.981 | -0.49% | 1.00x |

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

- Persisted scans: 2217; predictions: 19548; observations: 1342604.
- Matured sampled outcomes across 1/6/24/48h: 48066; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46198568369 · **Generation:** 2217 · **Legacy run:** 46198568369
**Main quote time:** 2026-11-28T22:53:07.370391+00:00 · **Legacy report time:** 2026-11-28T22:54:08.010486+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 431.01 | 83.36 | +0.10% | 1.03x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05237 | 78.52 | +0.10% | 1.02x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | SENT/USD | 0.024989 | 57.52 | -0.10% | 0.30x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 4 | BCH/USD | 211.31 | 43.99 | -0.38% | 0.76x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | VVV/USD | 25.981 | 38.30 | -0.49% | 1.00x | WEAK 29/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 430.13 | 95.78 | +0.10% | 1.03x | 16926 | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05234 | 83.54 | +0.10% | 1.02x | 16431 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

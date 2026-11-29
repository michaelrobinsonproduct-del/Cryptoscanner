# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T08:58:33.342491+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46244814106
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5c296599e5ac9b8251b21ca031999816bbfdb64a (atomic ledger/results publication)
**Ledger generation:** 2279 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05648 | 105.320 | 97.344 | +7.25% | +0.53% | 1.53x | 5.3 | 2026-11-29T08:58:31.069168+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 9.17665 | 43.901 | 52.141 | +1.51% | -0.11% | 0.23x | 5.0 | 2026-11-29T08:58:31.069168+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | TREAD/USD | 1.3455 | 39.232 | 47.600 | +5.18% | -3.17% | 1.75x | 40.4 | 2026-11-29T08:58:31.069168+00:00 | Not calibrated | WEAK 25/100 | EXTREME 99/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.02557 | 34.677 | 39.972 | +1.42% | +0.08% | 0.43x | 2.3 | 2026-11-29T08:58:31.069168+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | MON/USD | 0.00946 | 20.049 | 22.489 | +0.32% | +0.53% | 0.49x | 21.2 | 2026-11-29T08:58:31.069168+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.344 | 0.05648 | +0.53% | 1.53x |
| 2 | LINK/USD | 52.141 | 9.17665 | -0.11% | 0.23x |
| 3 | TREAD/USD | 47.600 | 1.3455 | -3.17% | 1.75x |
| 4 | SENT/USD | 39.972 | 0.02557 | +0.08% | 0.43x |
| 5 | MON/USD | 22.489 | 0.00946 | +0.53% | 0.49x |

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

- Persisted scans: 2279; predictions: 19960; observations: 1380325.
- Matured sampled outcomes across 1/6/24/48h: 50115; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46244814106 · **Generation:** 2279 · **Legacy run:** 46244814106
**Main quote time:** 2026-11-29T08:58:33.342491+00:00 · **Legacy report time:** 2026-11-29T08:59:32.976050+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05648 | 105.32 | +0.53% | 1.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 9.17665 | 43.90 | -0.11% | 0.23x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | TREAD/USD | 1.3455 | 39.23 | -3.17% | 1.75x | WEAK 25/100 | EXTREME 99/100 | Do nothing |
| 4 | SENT/USD | 0.02557 | 34.68 | +0.08% | 0.43x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 5 | MON/USD | 0.00946 | 20.05 | +0.53% | 0.49x | WEAK 30/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0561 | 88.72 | +0.53% | 1.53x | 25129 | STRONG 89/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

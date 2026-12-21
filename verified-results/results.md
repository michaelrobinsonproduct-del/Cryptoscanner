# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T23:37:56.607159+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50926407065
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 278634ff893442d052928ed34008e6bfd4187b8d (atomic ledger/results publication)
**Ledger generation:** 4940 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07982 | 80.224 | 64.640 | +4.87% | +0.87% | 2.12x | 7.5 | 2026-12-21T23:37:51.601405+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.095456 | 59.932 | 42.353 | +4.05% | +0.52% | 6.12x | 34.0 | 2026-12-21T23:37:51.601405+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64906 | 46.401 | 44.544 | +0.41% | -0.00% | 1.19x | 0.2 | 2026-12-21T23:37:51.601405+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | ENSO/USD | 0.3211 | 39.856 | 44.003 | +2.95% | -0.37% | 0.77x | 15.6 | 2026-12-21T23:37:51.601405+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 64.640 | 0.07982 | +0.87% | 2.12x |
| 2 | AUD/USD | 44.544 | 0.64906 | -0.00% | 1.19x |
| 3 | ENSO/USD | 44.003 | 0.3211 | -0.37% | 0.77x |
| 4 | CAP/USD | 42.353 | 0.095456 | +0.52% | 6.12x |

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

- Persisted scans: 4940; predictions: 48130; observations: 2984876.
- Matured sampled outcomes across 1/6/24/48h: 141579; gap abstentions: 48438. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50926407065 · **Generation:** 4940 · **Legacy run:** 50926407065
**Main quote time:** 2026-12-21T23:37:56.607159+00:00 · **Legacy report time:** 2026-12-21T23:38:46.910892+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07982 | 80.22 | +0.87% | 2.12x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.095456 | 59.93 | +0.52% | 6.12x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 3 | AUD/USD | 0.64906 | 46.40 | -0.00% | 1.19x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | ENSO/USD | 0.3211 | 39.86 | -0.37% | 0.77x | WEAK 20/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.095142 | 91.45 | +0.52% | 6.12x | 2762 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07982 | 82.14 | +0.87% | 2.12x | 3636 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

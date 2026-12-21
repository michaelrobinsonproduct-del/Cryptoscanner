# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T15:52:51.133213+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50837465198
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3003bb290f87d362612f530ae8d6c31c4185429 (atomic ledger/results publication)
**Ledger generation:** 4896 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PROS/USD | 0.6787 | 44.840 | 38.856 | +1.69% | +0.83% | 1.18x | 10.3 | 2026-12-21T15:52:49.375031+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006059 | 42.941 | 46.568 | +2.68% | +0.40% | 0.44x | 6.6 | 2026-12-21T15:52:49.375031+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.321 | 41.356 | 43.691 | +2.92% | -0.25% | 0.89x | 15.6 | 2026-12-21T15:52:49.375031+00:00 | Not calibrated | WEAK 21/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | AUD/USD | 0.64838 | 32.583 | 39.771 | +0.31% | -0.02% | 0.29x | 1.2 | 2026-12-21T15:52:49.375031+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 46.568 | 0.006059 | +0.40% | 0.44x |
| 2 | ENSO/USD | 43.691 | 0.321 | -0.25% | 0.89x |
| 3 | AUD/USD | 39.771 | 0.64838 | -0.02% | 0.29x |
| 4 | PROS/USD | 38.856 | 0.6787 | +0.83% | 1.18x |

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

- Persisted scans: 4896; predictions: 47895; observations: 2958304.
- Matured sampled outcomes across 1/6/24/48h: 141133; gap abstentions: 47705. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50837465198 · **Generation:** 4896 · **Legacy run:** 50837465198
**Main quote time:** 2026-12-21T15:52:51.133213+00:00 · **Legacy report time:** 2026-12-21T15:53:24.113041+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6787 | 44.84 | +0.83% | 1.18x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 2 | DRIFT/USD | 0.006059 | 42.94 | +0.40% | 0.44x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 3 | ENSO/USD | 0.321 | 41.36 | -0.25% | 0.89x | WEAK 21/100 | EXTREME 86/100 | Do nothing |
| 4 | AUD/USD | 0.64838 | 32.58 | -0.02% | 0.29x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PROS/USD ⭐ | 0.6787 | 46.84 | +0.83% | 1.18x | 5604 | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

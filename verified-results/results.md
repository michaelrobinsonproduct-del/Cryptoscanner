# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T12:02:41.760019+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50794914984
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3fb2d2067f1e9ec610220117c0c27d932111fdcd (atomic ledger/results publication)
**Ledger generation:** 4880 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08891 | 91.641 | 73.356 | +11.26% | +0.66% | 5.20x | 12.4 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ENSO/USD | 0.331 | 52.708 | 60.080 | +6.12% | +0.18% | 0.17x | 27.2 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | WEAK 36/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | PROS/USD | 0.6877 | 42.962 | 43.226 | +3.04% | +0.95% | 0.50x | 20.4 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | DRIFT/USD | 0.006083 | 41.337 | 46.080 | +3.08% | +0.06% | 0.49x | 13.1 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.64827 | 37.983 | 39.988 | +0.29% | +0.00% | 0.80x | 1.1 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | WEAK 39/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.7842 | 19.152 | 21.808 | +0.44% | -1.75% | 1.61x | 29.1 | 2026-12-21T12:02:37.310767+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 73.356 | 0.08891 | +0.66% | 5.20x |
| 2 | ENSO/USD | 60.080 | 0.331 | +0.18% | 0.17x |
| 3 | DRIFT/USD | 46.080 | 0.006083 | +0.06% | 0.49x |
| 4 | PROS/USD | 43.226 | 0.6877 | +0.95% | 0.50x |
| 5 | AUD/USD | 39.988 | 0.64827 | +0.00% | 0.80x |
| 6 | PIEVERSE/USD | 21.808 | 3.7842 | -1.75% | 1.61x |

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

- Persisted scans: 4880; predictions: 47804; observations: 2948640.
- Matured sampled outcomes across 1/6/24/48h: 140922; gap abstentions: 47328. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50794914984 · **Generation:** 4880 · **Legacy run:** 50794914984
**Main quote time:** 2026-12-21T12:02:41.760019+00:00 · **Legacy report time:** 2026-12-21T12:03:20.367160+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08891 | 91.64 | +0.66% | 5.20x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ENSO/USD | 0.331 | 52.71 | +0.18% | 0.17x | WEAK 36/100 | EXTREME 94/100 | Do nothing |
| 3 | PROS/USD | 0.6877 | 42.96 | +0.95% | 0.50x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 4 | DRIFT/USD | 0.006083 | 41.34 | +0.06% | 0.49x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 5 | AUD/USD | 0.64827 | 37.98 | +0.00% | 0.80x | WEAK 39/100 | HIGH 62/100 | Watch |
| 6 | PIEVERSE/USD | 3.7842 | 19.15 | -1.75% | 1.61x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08907 | 82.70 | +0.66% | 5.20x | 3277 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

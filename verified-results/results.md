# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T05:17:01.012037+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50584433179
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81409f6a5a0be1f19e5ac5b0224774d9a7a2e504 (atomic ledger/results publication)
**Ledger generation:** 4751 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ARB/USD | 0.1144 | 66.607 | 51.607 | +3.72% | +0.00% | 3.52x | 17.6 | 2026-12-20T05:16:57.130894+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 2 | VVV/USD | 29.541 | 58.954 | 66.289 | +3.38% | +0.21% | 0.16x | 10.8 | 2026-12-20T05:16:57.130894+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04615 | 56.752 | 59.235 | +3.75% | -0.17% | 0.84x | 13.0 | 2026-12-20T05:16:57.130894+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | PEARL/USD | 1.4855 | 42.878 | 38.406 | +1.57% | -1.04% | 1.97x | 17.5 | 2026-12-20T05:16:57.130894+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PONS/USD | 0.155 | 37.836 | 33.548 | +0.78% | +0.26% | 1.30x | 6.5 | 2026-12-20T05:16:57.130894+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.289 | 29.541 | +0.21% | 0.16x |
| 2 | STRK/USD | 59.235 | 0.04615 | -0.17% | 0.84x |
| 3 | ARB/USD | 51.607 | 0.1144 | +0.00% | 3.52x |
| 4 | PEARL/USD | 38.406 | 1.4855 | -1.04% | 1.97x |
| 5 | PONS/USD | 33.548 | 0.155 | +0.26% | 1.30x |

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

- Persisted scans: 4751; predictions: 46743; observations: 2870813.
- Matured sampled outcomes across 1/6/24/48h: 138031; gap abstentions: 45361. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50584433179 · **Generation:** 4751 · **Legacy run:** 50584433179
**Main quote time:** 2026-12-20T05:17:01.012037+00:00 · **Legacy report time:** 2026-12-20T05:17:34.970523+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD | 0.1144 | 66.61 | +0.00% | 3.52x | STRONG 73/100 | HIGH 66/100 | Watch |
| 2 | VVV/USD | 29.541 | 58.95 | +0.21% | 0.16x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.04615 | 56.75 | -0.17% | 0.84x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | PEARL/USD | 1.4855 | 42.88 | -1.04% | 1.97x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | PONS/USD ⭐ | 0.155 | 37.84 | +0.26% | 1.30x | MODERATE 64/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1551 | 34.90 | +0.26% | 1.30x | 4432 | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

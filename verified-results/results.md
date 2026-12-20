# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T05:02:46.081989+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50583134057
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0475eb4196f8f36eee4c69c14ec5fc689a21b0b4 (atomic ledger/results publication)
**Ledger generation:** 4750 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04615 | 72.794 | 57.055 | +3.75% | +0.24% | 2.45x | 17.3 | 2026-12-20T05:02:43.519286+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ARB/USD | 0.1137 | 59.550 | 47.115 | +3.08% | +1.15% | 1.67x | 17.6 | 2026-12-20T05:02:43.519286+00:00 | Not calibrated | STRONG 70/100 | HIGH 66/100 | Watch | WATCH |
| 3 | VVV/USD | 29.497 | 57.738 | 66.190 | +3.23% | +0.05% | 0.13x | 8.8 | 2026-12-20T05:02:43.519286+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5003 | 51.291 | 52.018 | +2.58% | -0.08% | 0.97x | 4.7 | 2026-12-20T05:02:43.519286+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1543 | 22.770 | 27.111 | +0.33% | -0.13% | 0.63x | 12.9 | 2026-12-20T05:02:43.519286+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 66.190 | 29.497 | +0.05% | 0.13x |
| 2 | STRK/USD | 57.055 | 0.04615 | +0.24% | 2.45x |
| 3 | PEARL/USD | 52.018 | 1.5003 | -0.08% | 0.97x |
| 4 | ARB/USD | 47.115 | 0.1137 | +1.15% | 1.67x |
| 5 | PONS/USD | 27.111 | 0.1543 | -0.13% | 0.63x |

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

- Persisted scans: 4750; predictions: 46738; observations: 2870211.
- Matured sampled outcomes across 1/6/24/48h: 138002; gap abstentions: 45349. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50583134057 · **Generation:** 4750 · **Legacy run:** 50583134057
**Main quote time:** 2026-12-20T05:02:46.081989+00:00 · **Legacy report time:** 2026-12-20T05:03:26.464664+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04615 | 72.79 | +0.24% | 2.45x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1137 | 59.55 | +1.15% | 1.67x | STRONG 80/100 | HIGH 66/100 | Consider small entry |
| 3 | VVV/USD | 29.497 | 57.74 | +0.05% | 0.13x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEARL/USD | 1.5003 | 51.29 | -0.08% | 0.97x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | PONS/USD | 0.1543 | 22.77 | -0.13% | 0.63x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04623 | 81.43 | +0.24% | 2.45x | 4281 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.1137 | 61.18 | +1.15% | 1.67x | 1856 | STRONG 81/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

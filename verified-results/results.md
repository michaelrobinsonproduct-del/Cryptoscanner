# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T15:46:28.488617+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51371419514
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8580b5142ee0412ab6bae6ae92ae6f3b6347ad78 (atomic ledger/results publication)
**Ledger generation:** 5170 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00851 | 76.340 | 74.791 | +6.51% | -0.81% | 1.56x | 23.5 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.1964 | 60.963 | 66.331 | +7.30% | -1.26% | 1.09x | 21.8 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | WEAK 30/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | JTO/USD | 0.15578 | 52.967 | 56.603 | +5.73% | +0.25% | 0.51x | 30.8 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | VVV/USD | 29.792 | 44.127 | 52.471 | +0.78% | +0.23% | 0.05x | 10.4 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDC/USD | 0.02504 | 38.824 | 28.571 | +0.76% | -0.95% | 6.83x | 16.0 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | WLFI/USD | 0.00656 | 33.463 | 39.547 | +2.02% | -0.15% | 0.47x | 15.3 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | XTEN/USD | 0.1676 | 19.242 | 21.673 | +0.36% | +0.00% | 0.76x | 23.9 | 2026-12-23T15:46:24.226779+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 74.791 | 0.00851 | -0.81% | 1.56x |
| 2 | RIVER/USD | 66.331 | 1.1964 | -1.26% | 1.09x |
| 3 | JTO/USD | 56.603 | 0.15578 | +0.25% | 0.51x |
| 4 | VVV/USD | 52.471 | 29.792 | +0.23% | 0.05x |
| 5 | WLFI/USD | 39.547 | 0.00656 | -0.15% | 0.47x |
| 6 | XDC/USD | 28.571 | 0.02504 | -0.95% | 6.83x |
| 7 | XTEN/USD | 21.673 | 0.1676 | +0.00% | 0.76x |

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

- Persisted scans: 5170; predictions: 49960; observations: 3122422.
- Matured sampled outcomes across 1/6/24/48h: 147189; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1063 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51371419514 · **Generation:** 5170 · **Legacy run:** 51371419514
**Main quote time:** 2026-12-23T15:46:28.488617+00:00 · **Legacy report time:** 2026-12-23T15:47:28.221328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00851 | 76.34 | -0.81% | 1.56x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 2 | RIVER/USD | 1.1964 | 60.96 | -1.26% | 1.09x | WEAK 30/100 | EXTREME 89/100 | Do nothing |
| 3 | JTO/USD | 0.15578 | 52.97 | +0.25% | 0.51x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 4 | VVV/USD | 29.792 | 44.13 | +0.23% | 0.05x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDC/USD | 0.02504 | 38.82 | -0.95% | 6.83x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 6 | WLFI/USD | 0.00656 | 33.46 | -0.15% | 0.47x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 7 | XTEN/USD | 0.1676 | 19.24 | +0.00% | 0.76x | WEAK 20/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T03:47:11.350275+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50576727571
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 226f6aa97c34c01f9bcf7c94386317d8f657f185 (atomic ledger/results publication)
**Ledger generation:** 4745 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.4987 | 58.640 | 49.155 | +2.48% | +1.35% | 1.27x | 9.3 | 2026-12-20T03:47:07.428856+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 2 | VVV/USD | 29.105 | 47.695 | 56.514 | +1.85% | -0.29% | 0.26x | 8.2 | 2026-12-20T03:47:07.428856+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ARB/USD | 0.1133 | 46.191 | 48.931 | +2.72% | +0.00% | 0.73x | 8.8 | 2026-12-20T03:47:07.428856+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10507 | 33.451 | 38.586 | +0.56% | +0.56% | 0.20x | 9.5 | 2026-12-20T03:47:07.428856+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.2063 | 8.223 | 19.015 | +0.73% | -0.62% | 0.23x | 37.5 | 2026-12-20T03:47:07.428856+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 56.514 | 29.105 | -0.29% | 0.26x |
| 2 | PEARL/USD | 49.155 | 1.4987 | +1.35% | 1.27x |
| 3 | ARB/USD | 48.931 | 0.1133 | +0.00% | 0.73x |
| 4 | ALGO/USD | 38.586 | 0.10507 | +0.56% | 0.20x |
| 5 | RIVER/USD | 19.015 | 1.2063 | -0.62% | 0.23x |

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

- Persisted scans: 4745; predictions: 46710; observations: 2867201.
- Matured sampled outcomes across 1/6/24/48h: 137855; gap abstentions: 45290. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50576727571 · **Generation:** 4745 · **Legacy run:** 50576727571
**Main quote time:** 2026-12-20T03:47:11.350275+00:00 · **Legacy report time:** 2026-12-20T03:47:45.033249+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4987 | 58.64 | +1.35% | 1.27x | STRONG 74/100 | HIGH 60/100 | Watch |
| 2 | VVV/USD | 29.105 | 47.70 | -0.29% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ARB/USD | 0.1133 | 46.19 | +0.00% | 0.73x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 4 | ALGO/USD | 0.10507 | 33.45 | +0.56% | 0.20x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | RIVER/USD | 1.2063 | 8.22 | -0.62% | 0.23x | WEAK 0/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4994 | 61.33 | +1.35% | 1.27x | 7799 | STRONG 71/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

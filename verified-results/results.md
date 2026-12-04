# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:01:28.320101+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47310172844
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** da829a91a4f1c1b778ecd371488329d243d40fde (atomic ledger/results publication)
**Ledger generation:** 2983 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10128 | 108.020 | 97.531 | +7.78% | +2.51% | 0.80x | 4.9 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02295 | 61.746 | 69.715 | +6.00% | -1.55% | 0.98x | 8.7 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | BASED/USD | 0.04278 | 46.374 | 53.669 | +4.44% | -1.11% | 0.83x | 16.4 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 23/100 | EXTREME 90/100 | Do nothing | WATCH |
| 4 | BILL/USD | 0.004426 | 42.264 | 33.296 | +0.57% | -1.21% | 3.00x | 9.0 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.090989 | 30.484 | 38.009 | +1.05% | -0.55% | 0.52x | 3.9 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.04588 | 27.593 | 31.916 | +0.37% | -0.67% | 0.90x | 8.7 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | RARE/USD | 0.01129 | 23.692 | 42.165 | +4.15% | -2.50% | 0.40x | 35.4 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 2/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | PIEVERSE/USD | 2.5841 | 17.853 | 18.745 | +0.78% | +0.56% | 0.63x | 39.1 | 2026-12-04T10:01:25.177782+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.531 | 0.10128 | +2.51% | 0.80x |
| 2 | STABLE/USD | 69.715 | 0.02295 | -1.55% | 0.98x |
| 3 | BASED/USD | 53.669 | 0.04278 | -1.11% | 0.83x |
| 4 | RARE/USD | 42.165 | 0.01129 | -2.50% | 0.40x |
| 5 | CAP/USD | 38.009 | 0.090989 | -0.55% | 0.52x |
| 6 | BILL/USD | 33.296 | 0.004426 | -1.21% | 3.00x |
| 7 | XPL/USD | 31.916 | 0.04588 | -0.67% | 0.90x |
| 8 | PIEVERSE/USD | 18.745 | 2.5841 | +0.56% | 0.63x |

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

- Persisted scans: 2983; predictions: 27221; observations: 1809608.
- Matured sampled outcomes across 1/6/24/48h: 74947; gap abstentions: 29737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47310172844 · **Generation:** 2983 · **Legacy run:** 47310172844
**Main quote time:** 2026-12-04T10:01:28.320101+00:00 · **Legacy report time:** 2026-12-04T10:02:06.676849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10128 | 108.02 | +2.51% | 0.80x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | STABLE/USD | 0.02295 | 61.75 | -1.55% | 0.98x | WEAK 36/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | BASED/USD | 0.04278 | 46.37 | -1.11% | 0.83x | WEAK 23/100 | EXTREME 90/100 | Do nothing |
| 4 | BILL/USD | 0.004426 | 42.26 | -1.21% | 3.00x | MODERATE 51/100 | VERY_HIGH 70/100 | Do nothing |
| 5 | CAP/USD | 0.090989 | 30.48 | -0.55% | 0.52x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | XPL/USD | 0.04588 | 27.59 | -0.67% | 0.90x | WEAK 19/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | RARE/USD | 0.01129 | 23.69 | -2.50% | 0.40x | WEAK 2/100 | EXTREME 100/100 | Do nothing |
| 8 | PIEVERSE/USD | 2.5841 | 17.85 | +0.56% | 0.63x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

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

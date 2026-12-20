# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T15:22:26.253723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50642428008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58507356c2afb6822a10dabe3e3c19a6a4432013 (atomic ledger/results publication)
**Ledger generation:** 4793 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.8701 | 84.513 | 70.823 | +7.64% | +0.39% | 2.17x | 16.6 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | STRONG 92/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10763 | 82.659 | 60.999 | +3.01% | +1.33% | 7.39x | 8.4 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04054 | 57.822 | 67.391 | +3.92% | -0.88% | 0.48x | 2.5 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | PROS/USD | 0.6717 | 50.104 | 63.251 | +11.88% | -2.27% | 0.82x | 28.4 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 20/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | PEARL/USD | 1.4913 | 47.882 | 44.613 | +1.97% | +0.31% | 1.17x | 10.7 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | RIVER/USD | 1.236 | 46.135 | 38.225 | +3.21% | -1.42% | 3.09x | 34.0 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | PONS/USD | 0.1649 | 44.825 | 55.882 | +7.22% | -0.37% | 0.08x | 42.5 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | ARB/USD | 0.114 | 43.084 | 52.373 | +3.35% | -0.09% | 0.11x | 17.6 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | BCH/USD | 184.21 | 35.541 | 32.398 | +0.28% | +0.07% | 1.28x | 6.0 | 2026-12-20T15:22:20.568319+00:00 | Not calibrated | WEAK 43/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PIEVERSE/USD | 70.823 | 3.8701 | +0.39% | 2.17x |
| 2 | NIGHT/USD | 67.391 | 0.04054 | -0.88% | 0.48x |
| 3 | PROS/USD | 63.251 | 0.6717 | -2.27% | 0.82x |
| 4 | ALGO/USD | 60.999 | 0.10763 | +1.33% | 7.39x |
| 5 | PONS/USD | 55.882 | 0.1649 | -0.37% | 0.08x |
| 6 | ARB/USD | 52.373 | 0.114 | -0.09% | 0.11x |
| 7 | PEARL/USD | 44.613 | 1.4913 | +0.31% | 1.17x |
| 8 | RIVER/USD | 38.225 | 1.236 | -1.42% | 3.09x |
| 9 | BCH/USD | 32.398 | 184.21 | +0.07% | 1.28x |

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

- Persisted scans: 4793; predictions: 47146; observations: 2896125.
- Matured sampled outcomes across 1/6/24/48h: 139227; gap abstentions: 45810. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50642428008 · **Generation:** 4793 · **Legacy run:** 50642428008
**Main quote time:** 2026-12-20T15:22:26.253723+00:00 · **Legacy report time:** 2026-12-20T15:23:03.567519+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8701 | 84.51 | +0.39% | 2.17x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10763 | 82.66 | +1.33% | 7.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04054 | 57.82 | -0.88% | 0.48x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | PROS/USD | 0.6717 | 50.10 | -2.27% | 0.82x | WEAK 20/100 | EXTREME 89/100 | Do nothing |
| 5 | PEARL/USD ⭐ | 1.4913 | 47.88 | +0.31% | 1.17x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 6 | RIVER/USD | 1.236 | 46.13 | -1.42% | 3.09x | WEAK 43/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | PONS/USD | 0.1649 | 44.83 | -0.37% | 0.08x | WEAK 12/100 | EXTREME 100/100 | Do nothing |
| 8 | ARB/USD | 0.114 | 43.08 | -0.09% | 0.11x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | BCH/USD | 184.21 | 35.54 | +0.07% | 1.28x | WEAK 43/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10759 | 80.13 | +1.33% | 7.39x | 7681 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 3.8593 | 78.33 | +0.39% | 2.17x | 3403 | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 3 | PEARL/USD ⭐ | 1.4913 | 50.97 | +0.31% | 1.17x | 7546 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, ALGO/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

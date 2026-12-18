# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T05:26:20.794268+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50231352520
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7547a099ee5814af0dd175bcaa47a25155e2e90c (atomic ledger/results publication)
**Ledger generation:** 4559 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5604 | 62.736 | 57.117 | +0.43% | -0.14% | 1.63x | 1.8 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1166 | 56.475 | 53.076 | +0.95% | -0.34% | 1.51x | 17.2 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LINK/USD | 7.49217 | 54.593 | 57.165 | +0.58% | -0.22% | 0.85x | 3.7 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00816 | 52.569 | 59.664 | +2.38% | +0.37% | 0.11x | 12.3 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | QNT/USD | 115.81 | 48.716 | 41.610 | +0.37% | -0.28% | 1.85x | 4.3 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AUD/USD | 0.64656 | 48.326 | 41.322 | +0.31% | -0.01% | 1.71x | 1.4 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10306 | 47.958 | 56.031 | +0.98% | -0.06% | 0.22x | 11.7 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 62.85 | 47.806 | 58.012 | +0.54% | -0.48% | 0.22x | 1.6 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.8224 | 37.081 | 37.025 | +0.39% | +0.02% | 1.00x | 20.7 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.279742 | 36.369 | 43.521 | +0.55% | +0.07% | 0.25x | 1.5 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5726 | 31.916 | 42.559 | +0.53% | -0.28% | 0.08x | 1.7 | 2026-12-18T05:26:12.230090+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 59.664 | 0.00816 | +0.37% | 0.11x |
| 2 | HYPE/USD | 58.012 | 62.85 | -0.48% | 0.22x |
| 3 | LINK/USD | 57.165 | 7.49217 | -0.22% | 0.85x |
| 4 | SUI/USD | 57.117 | 0.5604 | -0.14% | 1.63x |
| 5 | ALGO/USD | 56.031 | 0.10306 | -0.06% | 0.22x |
| 6 | ENA/USD | 53.076 | 0.1166 | -0.34% | 1.51x |
| 7 | TRX/USD | 43.521 | 0.279742 | +0.07% | 0.25x |
| 8 | DOT/USD | 42.559 | 0.5726 | -0.28% | 0.08x |
| 9 | QNT/USD | 41.610 | 115.81 | -0.28% | 1.85x |
| 10 | AUD/USD | 41.322 | 0.64656 | -0.01% | 1.71x |
| 11 | DGAI/USD | 37.025 | 0.8224 | +0.02% | 1.00x |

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

- Persisted scans: 4559; predictions: 44577; observations: 2755340.
- Matured sampled outcomes across 1/6/24/48h: 133018; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50231352520 · **Generation:** 4559 · **Legacy run:** 50231352520
**Main quote time:** 2026-12-18T05:26:20.794268+00:00 · **Legacy report time:** 2026-12-18T05:26:53.903799+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5604 | 62.74 | -0.14% | 1.63x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1166 | 56.48 | -0.34% | 1.51x | WEAK 43/100 | HIGH 67/100 | Watch |
| 3 | LINK/USD | 7.49217 | 54.59 | -0.22% | 0.85x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 4 | MON/USD | 0.00816 | 52.57 | +0.37% | 0.11x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | QNT/USD | 115.81 | 48.72 | -0.28% | 1.85x | WEAK 44/100 | HIGH 61/100 | Watch |
| 6 | AUD/USD | 0.64656 | 48.33 | -0.01% | 1.71x | WEAK 44/100 | HIGH 61/100 | Watch |
| 7 | ALGO/USD | 0.10306 | 47.96 | -0.06% | 0.22x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | HYPE/USD | 62.85 | 47.81 | -0.48% | 0.22x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DGAI/USD | 0.8224 | 37.08 | +0.02% | 1.00x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | TRX/USD | 0.279742 | 36.37 | +0.07% | 0.25x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5726 | 31.92 | -0.28% | 0.08x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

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

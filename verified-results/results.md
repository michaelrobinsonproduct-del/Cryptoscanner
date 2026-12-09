# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T06:44:06.281520+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48245484122
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2633b6d964856c16dca26d272cccf857ec92d300 (atomic ledger/results publication)
**Ledger generation:** 3510 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.043 | 65.244 | 76.446 | +6.78% | -1.44% | 0.60x | 2.3 | 2026-12-09T06:44:02.500718+00:00 | Not calibrated | WEAK 38/100 | EXTREME 85/100 | Do nothing | WATCH |
| 2 | PONS/USD | 0.1155 | 64.209 | 67.491 | +6.85% | -0.60% | 0.97x | 17.4 | 2026-12-09T06:44:02.500718+00:00 | Not calibrated | WEAK 32/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | XBT/USD | 47494.9 | 58.861 | 57.966 | +0.43% | -0.04% | 1.11x | 0.0 | 2026-12-09T06:44:02.500718+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.3119 | 47.144 | 53.607 | +3.48% | -0.06% | 0.39x | 9.6 | 2026-12-09T06:44:02.500718+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | W/USD | 0.007153 | 30.457 | 33.926 | +1.55% | -0.31% | 0.81x | 15.4 | 2026-12-09T06:44:02.500718+00:00 | Not calibrated | WEAK 15/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 76.446 | 0.043 | -1.44% | 0.60x |
| 2 | PONS/USD | 67.491 | 0.1155 | -0.60% | 0.97x |
| 3 | XBT/USD | 57.966 | 47494.9 | -0.04% | 1.11x |
| 4 | ANTS/USD | 53.607 | 0.3119 | -0.06% | 0.39x |
| 5 | W/USD | 33.926 | 0.007153 | -0.31% | 0.81x |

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

- Persisted scans: 3510; predictions: 32861; observations: 2127647.
- Matured sampled outcomes across 1/6/24/48h: 92944; gap abstentions: 35581. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48245484122 · **Generation:** 3510 · **Legacy run:** 48245484122
**Main quote time:** 2026-12-09T06:44:06.281520+00:00 · **Legacy report time:** 2026-12-09T06:44:43.141975+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.043 | 65.24 | -1.44% | 0.60x | WEAK 38/100 | EXTREME 85/100 | Do nothing |
| 2 | PONS/USD | 0.1155 | 64.21 | -0.60% | 0.97x | WEAK 32/100 | EXTREME 86/100 | Do nothing |
| 3 | XBT/USD | 47494.9 | 58.86 | -0.04% | 1.11x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | ANTS/USD | 0.3119 | 47.14 | -0.06% | 0.39x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | W/USD | 0.007153 | 30.46 | -0.31% | 0.81x | WEAK 15/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.07843 | 90.75 | +9.36% | 1.83x | 16674 | STRONG 80/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

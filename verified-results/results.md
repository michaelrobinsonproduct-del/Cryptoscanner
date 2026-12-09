# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:44:28.529858+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48206693020
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0fec4e26f9c2d39cae1a87507b606d5b0f606c74 (atomic ledger/results publication)
**Ledger generation:** 3481 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47423 | 61.429 | 56.902 | +0.27% | +0.01% | 1.45x | 0.0 | 2026-12-09T01:44:24.017927+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 2 | APE/USD | 0.04162 | 53.460 | 46.924 | +3.35% | +0.29% | 1.51x | 19.2 | 2026-12-09T01:44:24.017927+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 3 | INJ/USD | 5.089 | 42.319 | 39.588 | +0.45% | -0.31% | 1.43x | 3.9 | 2026-12-09T01:44:24.017927+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73954 | 35.200 | 35.006 | +0.26% | +0.10% | 0.97x | 21.9 | 2026-12-09T01:44:24.017927+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | SENT/USD | 0.02368 | 19.553 | 29.971 | +0.26% | -0.31% | 0.11x | 5.1 | 2026-12-09T01:44:24.017927+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.902 | 47423 | +0.01% | 1.45x |
| 2 | APE/USD | 46.924 | 0.04162 | +0.29% | 1.51x |
| 3 | INJ/USD | 39.588 | 5.089 | -0.31% | 1.43x |
| 4 | DGAI/USD | 35.006 | 0.73954 | +0.10% | 0.97x |
| 5 | SENT/USD | 29.971 | 0.02368 | -0.31% | 0.11x |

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

- Persisted scans: 3481; predictions: 32656; observations: 2110370.
- Matured sampled outcomes across 1/6/24/48h: 92353; gap abstentions: 35245. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48206693020 · **Generation:** 3481 · **Legacy run:** 48206693020
**Main quote time:** 2026-12-09T01:44:28.529858+00:00 · **Legacy report time:** 2026-12-09T01:45:05.318066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47423 | 61.43 | +0.01% | 1.45x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 2 | APE/USD | 0.04162 | 53.46 | +0.29% | 1.51x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 3 | INJ/USD | 5.089 | 42.32 | -0.31% | 1.43x | WEAK 41/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.73954 | 35.20 | +0.10% | 0.97x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 5 | SENT/USD | 0.02368 | 19.55 | -0.31% | 0.11x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73987 | 34.73 | +0.13% | 1.05x | 30836 | WEAK 42/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

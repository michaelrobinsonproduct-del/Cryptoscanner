# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:12:06.598564+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52430841201
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 29660492bee6f39eb95dd5a6af8f057a4efb1d32 (atomic ledger/results publication)
**Ledger generation:** 5740 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10916 | 69.595 | 53.539 | +2.39% | +0.21% | 2.53x | 11.9 | 2026-12-29T02:11:57.742272+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003541 | 61.826 | 57.313 | +1.35% | -0.11% | 1.51x | 5.7 | 2026-12-29T02:11:57.742272+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 37.284 | 58.331 | 61.672 | +1.55% | -0.42% | 0.88x | 8.3 | 2026-12-29T02:11:57.742272+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1251 | 32.753 | 36.822 | +0.56% | -0.72% | 0.95x | 16.0 | 2026-12-29T02:11:57.742272+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | STRK/USD | 0.05476 | 28.436 | 37.049 | +0.48% | -0.20% | 0.24x | 14.6 | 2026-12-29T02:11:57.742272+00:00 | Not calibrated | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 61.672 | 37.284 | -0.42% | 0.88x |
| 2 | PUMP/USD | 57.313 | 0.003541 | -0.11% | 1.51x |
| 3 | ALGO/USD | 53.539 | 0.10916 | +0.21% | 2.53x |
| 4 | STRK/USD | 37.049 | 0.05476 | -0.20% | 0.24x |
| 5 | ENA/USD | 36.822 | 0.1251 | -0.72% | 0.95x |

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

- Persisted scans: 5740; predictions: 54994; observations: 3466320.
- Matured sampled outcomes across 1/6/24/48h: 167780; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52430841201 · **Generation:** 5740 · **Legacy run:** 52430841201
**Main quote time:** 2026-12-29T02:12:06.598564+00:00 · **Legacy report time:** 2026-12-29T02:12:34.565638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10916 | 69.60 | +0.21% | 2.53x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD | 0.003541 | 61.83 | -0.11% | 1.51x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 37.284 | 58.33 | -0.42% | 0.88x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 4 | ENA/USD | 0.1251 | 32.75 | -0.72% | 0.95x | WEAK 16/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | STRK/USD | 0.05476 | 28.44 | -0.20% | 0.24x | WEAK 14/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10927 | 66.34 | +0.21% | 2.53x | 6290 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | RIVER/USD | 1.4232 | 36.45 | +0.08% | 1.02x | 3138 | WEAK 38/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

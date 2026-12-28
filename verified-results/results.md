# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T17:52:14.708742+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52351396815
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1b776e47fead5bb61cf46838465f24ed01b820f4 (atomic ledger/results publication)
**Ledger generation:** 5694 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.262 | 132.618 | 95.461 | +9.55% | +4.43% | 9.67x | 9.1 | 2026-12-28T17:52:10.813907+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10356 | 60.498 | 45.691 | +1.32% | -0.04% | 3.59x | 10.6 | 2026-12-28T17:52:10.813907+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.3832 | 49.052 | 53.442 | +3.92% | +0.25% | 0.43x | 13.0 | 2026-12-28T17:52:10.813907+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71573 | 46.396 | 42.120 | +0.40% | +0.35% | 1.25x | 7.8 | 2026-12-28T17:52:10.813907+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00895 | 30.120 | 38.617 | +1.94% | -1.10% | 0.70x | 22.4 | 2026-12-28T17:52:10.813907+00:00 | Not calibrated | WEAK 10/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.461 | 35.262 | +4.43% | 9.67x |
| 2 | RIVER/USD | 53.442 | 1.3832 | +0.25% | 0.43x |
| 3 | ALGO/USD | 45.691 | 0.10356 | -0.04% | 3.59x |
| 4 | DGAI/USD | 42.120 | 0.71573 | +0.35% | 1.25x |
| 5 | MON/USD | 38.617 | 0.00895 | -1.10% | 0.70x |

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

- Persisted scans: 5694; predictions: 54609; observations: 3438503.
- Matured sampled outcomes across 1/6/24/48h: 166702; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52351396815 · **Generation:** 5694 · **Legacy run:** 52351396815
**Main quote time:** 2026-12-28T17:52:14.708742+00:00 · **Legacy report time:** 2026-12-28T17:52:44.547576+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.262 | 132.62 | +4.43% | 9.67x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | ALGO/USD | 0.10356 | 60.50 | -0.04% | 3.59x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 3 | RIVER/USD | 1.3832 | 49.05 | +0.25% | 0.43x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.71573 | 46.40 | +0.35% | 1.25x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00895 | 30.12 | -1.10% | 0.70x | WEAK 10/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 35.164 | 100.00 | +4.43% | 9.67x | 8677 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.71519 | 35.86 | +0.35% | 1.25x | 42192 | MODERATE 58/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

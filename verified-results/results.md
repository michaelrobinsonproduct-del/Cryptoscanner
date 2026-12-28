# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T17:07:14.569294+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52343404963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2258648d30f0e24fd9ed7aad7b99b7e06102014e (atomic ledger/results publication)
**Ledger generation:** 5692 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.88 | 88.092 | 86.924 | +5.26% | -0.49% | 1.36x | 8.0 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00916 | 70.035 | 60.643 | +4.33% | -0.65% | 2.26x | 10.9 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.1038 | 53.596 | 47.883 | +1.56% | +0.74% | 1.20x | 9.7 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.4035 | 41.718 | 55.735 | +5.45% | -2.65% | 0.92x | 30.1 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | WEAK 16/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | JTO/USD | 0.16415 | 37.903 | 35.957 | +1.48% | -0.77% | 1.58x | 10.4 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00036529 | 28.884 | 38.215 | +3.31% | -0.86% | 0.50x | 32.6 | 2026-12-28T17:07:10.342116+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.924 | 33.88 | -0.49% | 1.36x |
| 2 | MON/USD | 60.643 | 0.00916 | -0.65% | 2.26x |
| 3 | RIVER/USD | 55.735 | 1.4035 | -2.65% | 0.92x |
| 4 | ALGO/USD | 47.883 | 0.1038 | +0.74% | 1.20x |
| 5 | AKE/USD | 38.215 | 0.00036529 | -0.86% | 0.50x |
| 6 | JTO/USD | 35.957 | 0.16415 | -0.77% | 1.58x |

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

- Persisted scans: 5692; predictions: 54600; observations: 3437295.
- Matured sampled outcomes across 1/6/24/48h: 166615; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52343404963 · **Generation:** 5692 · **Legacy run:** 52343404963
**Main quote time:** 2026-12-28T17:07:14.569294+00:00 · **Legacy report time:** 2026-12-28T17:07:38.737103+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.88 | 88.09 | -0.49% | 1.36x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00916 | 70.03 | -0.65% | 2.26x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.1038 | 53.60 | +0.74% | 1.20x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | RIVER/USD | 1.4035 | 41.72 | -2.65% | 0.92x | WEAK 16/100 | EXTREME 89/100 | Do nothing |
| 5 | JTO/USD | 0.16415 | 37.90 | -0.77% | 1.58x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | AKE/USD | 0.00036529 | 28.88 | -0.86% | 0.50x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1038 | 50.79 | +0.74% | 1.20x | 5530 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

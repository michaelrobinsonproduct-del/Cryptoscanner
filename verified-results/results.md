# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:59:21.147290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47320299348
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b431154b0c9e3f3ff112efde05306e0b33ea4252 (atomic ledger/results publication)
**Ledger generation:** 2989 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10182 | 99.491 | 95.579 | +8.35% | +0.39% | 1.19x | 8.8 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LUNA/USD | 4.218e-05 | 72.716 | 56.533 | +3.56% | +0.24% | 2.73x | 2.4 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | STABLE/USD | 0.0229 | 59.619 | 61.560 | +5.77% | -0.26% | 0.94x | 21.8 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 2.8194 | 55.815 | 64.605 | +9.96% | -1.67% | 0.96x | 27.8 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | WEAK 23/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.090551 | 48.170 | 33.374 | +0.56% | -0.04% | 2.80x | 6.1 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SPACE/USD | 0.006237 | 47.564 | 42.349 | +2.00% | +1.30% | 0.87x | 6.4 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004434 | 32.887 | 34.471 | +0.75% | -0.72% | 1.20x | 9.1 | 2026-12-04T10:59:14.211117+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.579 | 0.10182 | +0.39% | 1.19x |
| 2 | PIEVERSE/USD | 64.605 | 2.8194 | -1.67% | 0.96x |
| 3 | STABLE/USD | 61.560 | 0.0229 | -0.26% | 0.94x |
| 4 | LUNA/USD | 56.533 | 4.218e-05 | +0.24% | 2.73x |
| 5 | SPACE/USD | 42.349 | 0.006237 | +1.30% | 0.87x |
| 6 | BILL/USD | 34.471 | 0.004434 | -0.72% | 1.20x |
| 7 | CAP/USD | 33.374 | 0.090551 | -0.04% | 2.80x |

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

- Persisted scans: 2989; predictions: 27266; observations: 1813262.
- Matured sampled outcomes across 1/6/24/48h: 75049; gap abstentions: 29799. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47320299348 · **Generation:** 2989 · **Legacy run:** 47320299348
**Main quote time:** 2026-12-04T10:59:21.147290+00:00 · **Legacy report time:** 2026-12-04T11:00:03.995465+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10182 | 99.49 | +0.39% | 1.19x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | LUNA/USD | 4.218e-05 | 72.72 | +0.24% | 2.73x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | STABLE/USD | 0.0229 | 59.62 | -0.26% | 0.94x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 4 | PIEVERSE/USD ⭐ | 2.8194 | 55.81 | -1.67% | 0.96x | WEAK 33/100 | EXTREME 89/100 | Do nothing |
| 5 | CAP/USD | 0.090551 | 48.17 | -0.04% | 2.80x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 6 | SPACE/USD | 0.006237 | 47.56 | +1.30% | 0.87x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 7 | BILL/USD | 0.004434 | 32.89 | -0.72% | 1.20x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02119 | 90.70 | +5.61% | 5.56x | 5605 | STRONG 85/100 | EXTREME 87/100 | Do nothing |
| 2 | ALGO/USD ⭐ | 0.10178 | 86.96 | +0.39% | 1.19x | 48671 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 2.8115 | 67.51 | +0.10% | 1.04x | 2033 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ALGO/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

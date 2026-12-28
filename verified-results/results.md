# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T19:47:35.593240+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52370690951
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b18455c9126f347252b82dba5892e2963f726c7 (atomic ledger/results publication)
**Ledger generation:** 5703 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10418 | 54.709 | 51.576 | +1.93% | +0.32% | 1.15x | 8.7 | 2026-12-28T19:47:30.968382+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.3754 | 48.754 | 51.133 | +3.34% | -0.55% | 1.03x | 9.5 | 2026-12-28T19:47:30.968382+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00904 | 38.392 | 46.988 | +2.96% | -0.33% | 0.31x | 22.1 | 2026-12-28T19:47:30.968382+00:00 | Not calibrated | WEAK 14/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | PEARL/USD | 1.3627 | 37.356 | 42.531 | +1.38% | -0.54% | 0.75x | 5.9 | 2026-12-28T19:47:30.968382+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.71639 | 33.304 | 32.981 | +0.49% | +0.06% | 1.00x | 27.5 | 2026-12-28T19:47:30.968382+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 51.576 | 0.10418 | +0.32% | 1.15x |
| 2 | RIVER/USD | 51.133 | 1.3754 | -0.55% | 1.03x |
| 3 | MON/USD | 46.988 | 0.00904 | -0.33% | 0.31x |
| 4 | PEARL/USD | 42.531 | 1.3627 | -0.54% | 0.75x |
| 5 | DGAI/USD | 32.981 | 0.71639 | +0.06% | 1.00x |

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

- Persisted scans: 5703; predictions: 54664; observations: 3443944.
- Matured sampled outcomes across 1/6/24/48h: 166941; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52370690951 · **Generation:** 5703 · **Legacy run:** 52370690951
**Main quote time:** 2026-12-28T19:47:35.593240+00:00 · **Legacy report time:** 2026-12-28T19:48:13.703434+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10418 | 54.71 | +0.32% | 1.15x | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | RIVER/USD | 1.3754 | 48.75 | -0.55% | 1.03x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 3 | MON/USD | 0.00904 | 38.39 | -0.33% | 0.31x | WEAK 14/100 | EXTREME 88/100 | Do nothing |
| 4 | PEARL/USD | 1.3627 | 37.36 | -0.54% | 0.75x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | DGAI/USD ⭐ | 0.71639 | 33.30 | +0.06% | 1.00x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.373 | 95.50 | +1.15% | 2.76x | 10202 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10418 | 54.14 | +0.32% | 1.15x | 5879 | MODERATE 67/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.71539 | 34.36 | +0.06% | 1.00x | 42250 | WEAK 42/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ALGO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

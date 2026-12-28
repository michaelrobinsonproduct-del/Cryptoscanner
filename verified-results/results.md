# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T00:16:46.175524+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52192815263
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 42ae0e23df21d93c9815c40ca89129581b6ce628 (atomic ledger/results publication)
**Ledger generation:** 5619 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.51 | 63.072 | 57.417 | +0.45% | +0.23% | 1.45x | 1.4 | 2026-12-28T00:16:43.209100+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 400.84 | 51.253 | 51.525 | +0.31% | -0.25% | 1.10x | 11.2 | 2026-12-28T00:16:43.209100+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 3 | PEARL/USD | 1.3549 | 45.514 | 35.238 | +0.80% | +0.86% | 1.60x | 4.4 | 2026-12-28T00:16:43.209100+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 4 | AKT/USD | 0.3455 | 40.585 | 28.518 | +0.26% | +0.03% | 2.19x | 11.6 | 2026-12-28T00:16:43.209100+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 5 | MON/USD | 0.00882 | 25.557 | 31.268 | +0.46% | +0.00% | 0.43x | 11.3 | 2026-12-28T00:16:43.209100+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 57.417 | 69.51 | +0.23% | 1.45x |
| 2 | XMR/USD | 51.525 | 400.84 | -0.25% | 1.10x |
| 3 | PEARL/USD | 35.238 | 1.3549 | +0.86% | 1.60x |
| 4 | MON/USD | 31.268 | 0.00882 | +0.00% | 0.43x |
| 5 | AKT/USD | 28.518 | 0.3455 | +0.03% | 2.19x |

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

- Persisted scans: 5619; predictions: 54248; observations: 3393171.
- Matured sampled outcomes across 1/6/24/48h: 164846; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52192815263 · **Generation:** 5619 · **Legacy run:** 52192815263
**Main quote time:** 2026-12-28T00:16:46.175524+00:00 · **Legacy report time:** 2026-12-28T00:17:15.130585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.51 | 63.07 | +0.23% | 1.45x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 400.84 | 51.25 | -0.25% | 1.10x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 3 | PEARL/USD ⭐ | 1.3549 | 45.51 | +0.86% | 1.60x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 4 | AKT/USD | 0.3455 | 40.59 | +0.03% | 2.19x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 5 | MON/USD | 0.00882 | 25.56 | +0.00% | 0.43x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.49 | 56.65 | +0.23% | 1.45x | 7400 | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.3552 | 42.66 | +0.86% | 1.60x | 6009 | STRONG 76/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

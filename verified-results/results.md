# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:03:24.609622+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50995570652
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 929acc04f70d3e7dbe77319565897e02ea4c6e8a (atomic ledger/results publication)
**Ledger generation:** 4984 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08248 | 67.711 | 52.772 | +2.77% | -0.01% | 3.07x | 6.1 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15182 | 65.447 | 66.374 | +2.80% | +0.16% | 0.83x | 16.5 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | FET/USD | 0.0814 | 64.883 | 44.279 | +3.04% | +1.12% | 8.86x | 24.6 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | VVV/USD | 29.484 | 62.076 | 61.517 | +1.29% | +0.32% | 0.90x | 3.4 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BCH/USD | 177.37 | 51.942 | 38.680 | +0.52% | -0.35% | 79.86x | 6.2 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2402 | 46.839 | 34.874 | +0.46% | -0.12% | 2.26x | 8.3 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 7 | ENSO/USD | 0.3428 | 45.724 | 56.146 | +6.53% | -0.44% | 0.18x | 41.0 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.097013 | 39.779 | 40.575 | +1.58% | +0.05% | 0.90x | 4.3 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4398 | 38.204 | 43.479 | +1.46% | -0.32% | 0.63x | 4.2 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | PROS/USD | 0.6791 | 37.944 | 34.875 | +1.98% | +1.16% | 0.72x | 20.6 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | DCR/USD | 7.432 | 31.588 | 39.707 | +1.81% | -0.07% | 0.22x | 9.4 | 2026-12-22T07:03:19.243793+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 66.374 | 0.15182 | +0.16% | 0.83x |
| 2 | VVV/USD | 61.517 | 29.484 | +0.32% | 0.90x |
| 3 | ENSO/USD | 56.146 | 0.3428 | -0.44% | 0.18x |
| 4 | CC/USD | 52.772 | 0.08248 | -0.01% | 3.07x |
| 5 | FET/USD | 44.279 | 0.0814 | +1.12% | 8.86x |
| 6 | PEARL/USD | 43.479 | 1.4398 | -0.32% | 0.63x |
| 7 | CAP/USD | 40.575 | 0.097013 | +0.05% | 0.90x |
| 8 | DCR/USD | 39.707 | 7.432 | -0.07% | 0.22x |
| 9 | BCH/USD | 38.680 | 177.37 | -0.35% | 79.86x |
| 10 | PROS/USD | 34.875 | 0.6791 | +1.16% | 0.72x |
| 11 | WLD/USD | 34.874 | 0.2402 | -0.12% | 2.26x |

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

- Persisted scans: 4984; predictions: 48498; observations: 3011449.
- Matured sampled outcomes across 1/6/24/48h: 142256; gap abstentions: 48669. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50995570652 · **Generation:** 4984 · **Legacy run:** 50995570652
**Main quote time:** 2026-12-22T07:03:24.609622+00:00 · **Legacy report time:** 2026-12-22T07:04:14.520519+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.08248 | 67.71 | -0.01% | 3.07x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 2 | ONDO/USD | 0.15182 | 65.45 | +0.16% | 0.83x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | FET/USD ⭐ | 0.0814 | 64.88 | +1.12% | 8.86x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 4 | VVV/USD | 29.484 | 62.08 | +0.32% | 0.90x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 177.37 | 51.94 | -0.35% | 79.86x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | WLD/USD | 0.2402 | 46.84 | -0.12% | 2.26x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 7 | ENSO/USD | 0.3428 | 45.72 | -0.44% | 0.18x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 8 | CAP/USD | 0.097013 | 39.78 | +0.05% | 0.90x | WEAK 40/100 | HIGH 67/100 | Watch |
| 9 | PEARL/USD | 1.4398 | 38.20 | -0.32% | 0.63x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | PROS/USD | 0.6791 | 37.94 | +1.16% | 0.72x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 11 | DCR/USD | 7.432 | 31.59 | -0.07% | 0.22x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0814 | 73.01 | +1.12% | 8.86x | 4457 | STRONG 92/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

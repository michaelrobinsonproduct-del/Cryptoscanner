# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T15:11:51.014201+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52321740510
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a2eb5cbf98423e1d0d3e7f8142643487e3dff6bc (atomic ledger/results publication)
**Ledger generation:** 5681 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4315 | 73.132 | 70.688 | +7.55% | -0.28% | 1.38x | 14.0 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | VVV/USD | 33.391 | 71.989 | 71.187 | +3.74% | +1.26% | 0.45x | 12.0 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | JTO/USD | 0.16529 | 57.761 | 42.670 | +2.19% | +0.02% | 2.65x | 6.7 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00037795 | 55.846 | 61.436 | +6.89% | -0.05% | 0.46x | 29.9 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10403 | 51.308 | 49.663 | +1.78% | +0.27% | 1.03x | 9.6 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CAP/USD | 0.105233 | 50.888 | 51.733 | +3.93% | -1.25% | 1.54x | 32.2 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.71725 | 38.871 | 38.167 | +0.61% | +0.31% | 0.92x | 18.6 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XCN/USD | 0.002678 | 38.532 | 40.957 | +3.08% | +0.49% | 0.52x | 26.2 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00897 | 32.116 | 39.114 | +2.16% | -0.22% | 0.41x | 22.3 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 11/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.11373 | 24.857 | 31.743 | +0.38% | +0.02% | 0.30x | 22.9 | 2026-12-28T15:11:45.298431+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 71.187 | 33.391 | +1.26% | 0.45x |
| 2 | RIVER/USD | 70.688 | 1.4315 | -0.28% | 1.38x |
| 3 | AKE/USD | 61.436 | 0.00037795 | -0.05% | 0.46x |
| 4 | CAP/USD | 51.733 | 0.105233 | -1.25% | 1.54x |
| 5 | ALGO/USD | 49.663 | 0.10403 | +0.27% | 1.03x |
| 6 | JTO/USD | 42.670 | 0.16529 | +0.02% | 2.65x |
| 7 | XCN/USD | 40.957 | 0.002678 | +0.49% | 0.52x |
| 8 | MON/USD | 39.114 | 0.00897 | -0.22% | 0.41x |
| 9 | DGAI/USD | 38.167 | 0.71725 | +0.31% | 0.92x |
| 10 | USELESS/USD | 31.743 | 0.11373 | +0.02% | 0.30x |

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

- Persisted scans: 5681; predictions: 54516; observations: 3430640.
- Matured sampled outcomes across 1/6/24/48h: 166361; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52321740510 · **Generation:** 5681 · **Legacy run:** 52321740510
**Main quote time:** 2026-12-28T15:11:51.014201+00:00 · **Legacy report time:** 2026-12-28T15:12:16.463985+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.4315 | 73.13 | -0.28% | 1.38x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 2 | VVV/USD | 33.391 | 71.99 | +1.26% | 0.45x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 3 | JTO/USD | 0.16529 | 57.76 | +0.02% | 2.65x | STRONG 74/100 | HIGH 67/100 | Watch |
| 4 | AKE/USD | 0.00037795 | 55.85 | -0.05% | 0.46x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 5 | ALGO/USD ⭐ | 0.10403 | 51.31 | +0.27% | 1.03x | STRONG 71/100 | HIGH 62/100 | Watch |
| 6 | CAP/USD | 0.105233 | 50.89 | -1.25% | 1.54x | WEAK 35/100 | VERY_HIGH 77/100 | Do nothing |
| 7 | DGAI/USD | 0.71725 | 38.87 | +0.31% | 0.92x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | XCN/USD | 0.002678 | 38.53 | +0.49% | 0.52x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 9 | MON/USD | 0.00897 | 32.12 | -0.22% | 0.41x | WEAK 11/100 | EXTREME 93/100 | Do nothing |
| 10 | USELESS/USD | 0.11373 | 24.86 | +0.02% | 0.30x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10403 | 53.09 | +0.27% | 1.03x | 5280 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

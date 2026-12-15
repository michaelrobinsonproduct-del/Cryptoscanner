# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T01:47:55.685543+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49440846477
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e422e15a0b6391097ae1a10e10d3d9171c36aa3 (atomic ledger/results publication)
**Ledger generation:** 4187 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1390.82 | 67.087 | 58.386 | +0.52% | +0.06% | 1.84x | 0.6 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09222 | 63.767 | 48.821 | +1.34% | -0.01% | 3.78x | 11.9 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 3 | XRP/USD | 0.74817 | 57.426 | 57.286 | +0.37% | +0.06% | 0.98x | 0.7 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LTC/USD | 39.73 | 57.345 | 55.862 | +0.30% | -0.38% | 1.34x | 2.5 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 634.7 | 55.201 | 55.176 | +0.32% | +0.17% | 0.92x | 4.1 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | MON/USD | 0.00737 | 50.926 | 37.275 | +1.38% | -0.27% | 3.66x | 27.1 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.04234 | 40.391 | 38.068 | +2.92% | +1.02% | 0.72x | 33.1 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.129325 | 38.774 | 40.859 | +0.70% | +0.23% | 0.68x | 3.6 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SAPIEN/USD | 0.03873 | 29.580 | 34.034 | +0.81% | +0.15% | 0.48x | 7.7 | 2026-12-15T01:47:50.518552+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.386 | 1390.82 | +0.06% | 1.84x |
| 2 | XRP/USD | 57.286 | 0.74817 | +0.06% | 0.98x |
| 3 | LTC/USD | 55.862 | 39.73 | -0.38% | 1.34x |
| 4 | ZEC/USD | 55.176 | 634.7 | +0.17% | 0.92x |
| 5 | ALGO/USD | 48.821 | 0.09222 | -0.01% | 3.78x |
| 6 | CAP/USD | 40.859 | 0.129325 | +0.23% | 0.68x |
| 7 | FIGHT/USD | 38.068 | 0.04234 | +1.02% | 0.72x |
| 8 | MON/USD | 37.275 | 0.00737 | -0.27% | 3.66x |
| 9 | SAPIEN/USD | 34.034 | 0.03873 | +0.15% | 0.48x |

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

- Persisted scans: 4187; predictions: 40218; observations: 2532920.
- Matured sampled outcomes across 1/6/24/48h: 120038; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49440846477 · **Generation:** 4187 · **Legacy run:** 49440846477
**Main quote time:** 2026-12-15T01:47:55.685543+00:00 · **Legacy report time:** 2026-12-15T01:48:25.310931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1390.82 | 67.09 | +0.06% | 1.84x | STRONG 79/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.09222 | 63.77 | -0.01% | 3.78x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 3 | XRP/USD | 0.74817 | 57.43 | +0.06% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 4 | LTC/USD | 39.73 | 57.35 | -0.38% | 1.34x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 634.7 | 55.20 | +0.17% | 0.92x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | MON/USD | 0.00737 | 50.93 | -0.27% | 3.66x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 7 | FIGHT/USD | 0.04234 | 40.39 | +1.02% | 0.72x | WEAK 40/100 | EXTREME 87/100 | Do nothing |
| 8 | CAP/USD | 0.129325 | 38.77 | +0.23% | 0.68x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | SAPIEN/USD | 0.03873 | 29.58 | +0.15% | 0.48x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1391.66 | 60.55 | +0.06% | 1.84x | 41008 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

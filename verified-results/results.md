# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T00:58:37.832941+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49433424909
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dfd70f8740bf4c65278bcff41b8a3ef42f21a14 (atomic ledger/results publication)
**Ledger generation:** 4182 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1390.02 | 60.789 | 58.232 | +0.47% | -0.08% | 1.29x | 0.1 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.74814 | 60.486 | 57.525 | +0.37% | +0.12% | 1.24x | 0.1 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LTC/USD | 39.82 | 52.358 | 54.943 | +0.53% | +0.13% | 0.68x | 7.5 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.043 | 49.989 | 44.290 | +1.58% | +2.18% | 0.48x | 23.3 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09181 | 39.922 | 47.858 | +0.89% | +0.32% | 0.05x | 6.5 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.04142 | 39.566 | 22.994 | +0.68% | +0.31% | 2.73x | 31.4 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | XAUT/USD | 3664.2 | 37.736 | 35.040 | +0.47% | +0.19% | 1.18x | 0.5 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 8 | MON/USD | 0.00736 | 34.703 | 36.038 | +1.24% | +0.00% | 0.87x | 27.2 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | SAPIEN/USD | 0.03852 | 32.899 | 32.746 | +0.26% | +0.21% | 0.91x | 2.6 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.83625 | 32.397 | 33.589 | +0.75% | -0.32% | 1.04x | 33.1 | 2026-12-15T00:58:32.819581+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.232 | 1390.02 | -0.08% | 1.29x |
| 2 | XRP/USD | 57.525 | 0.74814 | +0.12% | 1.24x |
| 3 | LTC/USD | 54.943 | 39.82 | +0.13% | 0.68x |
| 4 | ALGO/USD | 47.858 | 0.09181 | +0.32% | 0.05x |
| 5 | STRK/USD | 44.290 | 0.043 | +2.18% | 0.48x |
| 6 | MON/USD | 36.038 | 0.00736 | +0.00% | 0.87x |
| 7 | XAUT/USD | 35.040 | 3664.2 | +0.19% | 1.18x |
| 8 | DGAI/USD | 33.589 | 0.83625 | -0.32% | 1.04x |
| 9 | SAPIEN/USD | 32.746 | 0.03852 | +0.21% | 0.91x |
| 10 | FIGHT/USD | 22.994 | 0.04142 | +0.31% | 2.73x |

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

- Persisted scans: 4182; predictions: 40172; observations: 2529910.
- Matured sampled outcomes across 1/6/24/48h: 119897; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49433424909 · **Generation:** 4182 · **Legacy run:** 49433424909
**Main quote time:** 2026-12-15T00:58:37.832941+00:00 · **Legacy report time:** 2026-12-15T00:59:07.198789+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1390.02 | 60.79 | -0.08% | 1.29x | WEAK 40/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD ⭐ | 0.74814 | 60.49 | +0.12% | 1.24x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | LTC/USD | 39.82 | 52.36 | +0.13% | 0.68x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD | 0.043 | 49.99 | +2.18% | 0.48x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 5 | ALGO/USD | 0.09181 | 39.92 | +0.32% | 0.05x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | FIGHT/USD ⭐ | 0.04142 | 39.57 | +0.31% | 2.73x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 7 | XAUT/USD ⭐ | 3664.2 | 37.74 | +0.19% | 1.18x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | MON/USD | 0.00736 | 34.70 | +0.00% | 0.87x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | SAPIEN/USD | 0.03852 | 32.90 | +0.21% | 0.91x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 10 | DGAI/USD | 0.83625 | 32.40 | -0.32% | 1.04x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.74815 | 57.49 | +0.12% | 1.24x | 23792 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 2 | FIGHT/USD ⭐ | 0.04142 | 39.69 | +0.31% | 2.73x | 2559 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | XAUT/USD ⭐ | 3664.2 | 28.78 | +0.19% | 1.18x | 1268 | MODERATE 49/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XRP/USD, FIGHT/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

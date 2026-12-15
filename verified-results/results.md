# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T01:26:59.285296+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49437960055
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 65edac66cc9dd3400817140a1dc8afd6af6ddde4 (atomic ledger/results publication)
**Ledger generation:** 4185 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.0788 | 56.801 | 60.611 | +4.65% | +0.05% | 0.59x | 14.0 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09186 | 53.819 | 43.740 | +0.95% | +0.35% | 1.83x | 16.3 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1390.47 | 53.181 | 58.460 | +0.50% | +0.04% | 0.45x | 0.1 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 39.99 | 51.947 | 59.214 | +0.96% | +0.03% | 0.26x | 5.0 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.74796 | 51.883 | 57.222 | +0.35% | -0.13% | 0.53x | 0.4 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.129138 | 47.643 | 33.526 | +0.55% | -0.18% | 3.87x | 16.0 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.04202 | 46.090 | 40.745 | +2.14% | +1.52% | 0.78x | 16.7 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | MON/USD | 0.00739 | 43.390 | 45.849 | +1.65% | +0.00% | 0.75x | 13.5 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SAPIEN/USD | 0.0387 | 42.591 | 32.183 | +0.73% | +0.94% | 1.57x | 10.3 | 2026-12-15T01:26:54.299822+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 60.611 | 0.0788 | +0.05% | 0.59x |
| 2 | LTC/USD | 59.214 | 39.99 | +0.03% | 0.26x |
| 3 | ETH/USD | 58.460 | 1390.47 | +0.04% | 0.45x |
| 4 | XRP/USD | 57.222 | 0.74796 | -0.13% | 0.53x |
| 5 | MON/USD | 45.849 | 0.00739 | +0.00% | 0.75x |
| 6 | ALGO/USD | 43.740 | 0.09186 | +0.35% | 1.83x |
| 7 | FIGHT/USD | 40.745 | 0.04202 | +1.52% | 0.78x |
| 8 | CAP/USD | 33.526 | 0.129138 | -0.18% | 3.87x |
| 9 | SAPIEN/USD | 32.183 | 0.0387 | +0.94% | 1.57x |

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

- Persisted scans: 4185; predictions: 40200; observations: 2531716.
- Matured sampled outcomes across 1/6/24/48h: 119980; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49437960055 · **Generation:** 4185 · **Legacy run:** 49437960055
**Main quote time:** 2026-12-15T01:26:59.285296+00:00 · **Legacy report time:** 2026-12-15T01:27:19.974985+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.0788 | 56.80 | +0.05% | 0.59x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09186 | 53.82 | +0.35% | 1.83x | STRONG 77/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD | 1390.47 | 53.18 | +0.04% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 39.99 | 51.95 | +0.03% | 0.26x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.74796 | 51.88 | -0.13% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CAP/USD | 0.129138 | 47.64 | -0.18% | 3.87x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 7 | FIGHT/USD | 0.04202 | 46.09 | +1.52% | 0.78x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 8 | MON/USD | 0.00739 | 43.39 | +0.00% | 0.75x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | SAPIEN/USD ⭐ | 0.0387 | 42.59 | +0.94% | 1.57x | STRONG 71/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09201 | 48.91 | +0.35% | 1.83x | 6916 | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.0387 | 47.03 | +0.94% | 1.57x | 5098 | STRONG 79/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, SAPIEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

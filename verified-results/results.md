# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T17:18:20.483114+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47383925106
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 23aaec9a70c16a193c2d205ff0da9ab94bccaed4 (atomic ledger/results publication)
**Ledger generation:** 3024 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02592 | 76.861 | 79.253 | +8.00% | +0.39% | 0.57x | 15.5 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09639 | 67.943 | 67.837 | +2.58% | +1.14% | 0.44x | 10.4 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | GBP/USD | 1.30031 | 63.631 | 56.882 | +0.29% | +0.03% | 1.66x | 0.3 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.8035 | 61.803 | 60.761 | +9.34% | +0.13% | 1.04x | 35.0 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | MEGA/USD | 0.03776 | 54.352 | 38.159 | +2.53% | +0.24% | 2.80x | 21.3 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | PAXG/USD | 3743.6 | 50.639 | 54.742 | +0.94% | -0.06% | 0.62x | 1.6 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.04589 | 47.443 | 34.500 | +0.39% | -0.41% | 3.72x | 2.2 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XAUT/USD | 3742 | 45.349 | 51.324 | +0.94% | -0.03% | 0.42x | 0.3 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ARB/USD | 0.1223 | 41.273 | 46.544 | +1.92% | +0.65% | 0.15x | 16.4 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | STABLE/USD | 0.02233 | 29.683 | 36.349 | +3.14% | -0.35% | 0.51x | 35.9 | 2026-12-04T17:18:13.591136+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 79.253 | 0.02592 | +0.39% | 0.57x |
| 2 | ALGO/USD | 67.837 | 0.09639 | +1.14% | 0.44x |
| 3 | PIEVERSE/USD | 60.761 | 2.8035 | +0.13% | 1.04x |
| 4 | GBP/USD | 56.882 | 1.30031 | +0.03% | 1.66x |
| 5 | PAXG/USD | 54.742 | 3743.6 | -0.06% | 0.62x |
| 6 | XAUT/USD | 51.324 | 3742 | -0.03% | 0.42x |
| 7 | ARB/USD | 46.544 | 0.1223 | +0.65% | 0.15x |
| 8 | MEGA/USD | 38.159 | 0.03776 | +0.24% | 2.80x |
| 9 | STABLE/USD | 36.349 | 0.02233 | -0.35% | 0.51x |
| 10 | XPL/USD | 34.500 | 0.04589 | -0.41% | 3.72x |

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

- Persisted scans: 3024; predictions: 27531; observations: 1834157.
- Matured sampled outcomes across 1/6/24/48h: 75848; gap abstentions: 30222. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47383925106 · **Generation:** 3024 · **Legacy run:** 47383925106
**Main quote time:** 2026-12-04T17:18:20.483114+00:00 · **Legacy report time:** 2026-12-04T17:18:54.214391+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02592 | 76.86 | +0.39% | 0.57x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 2 | ALGO/USD | 0.09639 | 67.94 | +1.14% | 0.44x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 3 | GBP/USD | 1.30031 | 63.63 | +0.03% | 1.66x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 2.8035 | 61.80 | +0.13% | 1.04x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 5 | MEGA/USD ⭐ | 0.03776 | 54.35 | +0.24% | 2.80x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 6 | PAXG/USD | 3743.6 | 50.64 | -0.06% | 0.62x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XPL/USD | 0.04589 | 47.44 | -0.41% | 3.72x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 8 | XAUT/USD | 3742 | 45.35 | -0.03% | 0.42x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ARB/USD | 0.1223 | 41.27 | +0.65% | 0.15x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | STABLE/USD | 0.02233 | 29.68 | -0.35% | 0.51x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.8035 | 68.00 | +0.13% | 1.04x | 2099 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 2 | MEGA/USD ⭐ | 0.03772 | 47.82 | +0.24% | 2.80x | 1229 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, MEGA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

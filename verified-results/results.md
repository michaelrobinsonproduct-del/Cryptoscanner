# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:04:16.939225+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49722657340
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fe7bed559a563990b43e30200bc20a7e027da370 (atomic ledger/results publication)
**Ledger generation:** 4339 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.73 | 93.550 | 90.373 | +5.22% | +0.14% | 1.25x | 2.3 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.59 | 89.195 | 71.031 | +2.51% | +0.63% | 3.91x | 3.1 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 151.325 | 81.452 | 83.765 | +4.79% | +0.13% | 0.70x | 9.5 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | RE/USD | 0.16739 | 74.407 | 66.386 | +6.79% | -0.52% | 2.06x | 18.6 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ETH/USD | 1408.12 | 72.617 | 69.663 | +2.10% | +0.32% | 1.13x | 0.1 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.0996 | 71.739 | 52.229 | +0.39% | +0.90% | 3.29x | 11.0 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | XMR/USD | 358.19 | 71.621 | 67.481 | +2.54% | +0.35% | 1.24x | 10.6 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 8 | VVV/USD | 24.14 | 71.494 | 79.858 | +4.87% | +0.22% | 0.05x | 6.2 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 55.97 | 66.425 | 68.791 | +2.10% | +0.30% | 0.61x | 1.8 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 45043.6 | 65.928 | 67.725 | +1.82% | +0.24% | 0.70x | 0.0 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 435.32 | 65.251 | 60.189 | +1.21% | +0.21% | 1.40x | 1.6 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.8042 | 64.991 | 70.496 | +6.09% | -0.47% | 0.69x | 10.0 | 2026-12-16T05:04:08.267447+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 90.373 | 42.73 | +0.14% | 1.25x |
| 2 | TAO/USD | 83.765 | 151.325 | +0.13% | 0.70x |
| 3 | VVV/USD | 79.858 | 24.14 | +0.22% | 0.05x |
| 4 | HYPE/USD | 71.031 | 63.59 | +0.63% | 3.91x |
| 5 | TRUMP/USD | 70.496 | 0.8042 | -0.47% | 0.69x |
| 6 | ETH/USD | 69.663 | 1408.12 | +0.32% | 1.13x |
| 7 | SOL/USD | 68.791 | 55.97 | +0.30% | 0.61x |
| 8 | XBT/USD | 67.725 | 45043.6 | +0.24% | 0.70x |
| 9 | XMR/USD | 67.481 | 358.19 | +0.35% | 1.24x |
| 10 | RE/USD | 66.386 | 0.16739 | -0.52% | 2.06x |
| 11 | BNB/USD | 60.189 | 435.32 | +0.21% | 1.40x |
| 12 | ALGO/USD | 52.229 | 0.0996 | +0.90% | 3.29x |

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

- Persisted scans: 4339; predictions: 41962; observations: 2623482.
- Matured sampled outcomes across 1/6/24/48h: 123635; gap abstentions: 39133. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49722657340 · **Generation:** 4339 · **Legacy run:** 49722657340
**Main quote time:** 2026-12-16T05:04:16.939225+00:00 · **Legacy report time:** 2026-12-16T05:04:44.630289+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.73 | 93.55 | +0.14% | 1.25x | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.59 | 89.19 | +0.63% | 3.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 151.325 | 81.45 | +0.13% | 0.70x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | RE/USD | 0.16739 | 74.41 | -0.52% | 2.06x | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 5 | ETH/USD ⭐ | 1408.12 | 72.62 | +0.32% | 1.13x | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.0996 | 71.74 | +0.90% | 3.29x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 7 | XMR/USD ⭐ | 358.19 | 71.62 | +0.35% | 1.24x | STRONG 76/100 | HIGH 68/100 | Watch |
| 8 | VVV/USD | 24.14 | 71.49 | +0.22% | 0.05x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 55.97 | 66.43 | +0.30% | 0.61x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 45043.6 | 65.93 | +0.24% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 435.32 | 65.25 | +0.21% | 1.40x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | TRUMP/USD | 0.8042 | 64.99 | -0.47% | 0.69x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.69 | 92.04 | +0.14% | 1.25x | 20267 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.59 | 88.93 | +0.63% | 3.91x | 17644 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1408.15 | 78.59 | +0.32% | 1.13x | 44159 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | TRUST/USD | 0.07786 | 75.24 | +0.82% | 1.09x | 4277 | STRONG 73/100 | HIGH 67/100 | Watch |
| 5 | PONS/USD | 0.1476 | 72.90 | +0.14% | 1.06x | 4944 | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 6 | XMR/USD ⭐ | 357.91 | 70.13 | +0.35% | 1.24x | 10430 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, HYPE/USD, ETH/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

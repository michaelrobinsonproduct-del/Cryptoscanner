# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:38:59.510223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49616545402
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4992ca67bc8f7ec76e4f2650a74fa8a13afa8e03 (atomic ledger/results publication)
**Ledger generation:** 4280 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09874 | 98.754 | 93.918 | +8.51% | +1.22% | 0.87x | 12.2 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.85 | 95.875 | 86.317 | +4.81% | +0.42% | 1.74x | 4.7 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.04519 | 88.046 | 74.632 | +6.76% | +1.62% | 1.53x | 31.1 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | CRV/USD | 0.1226 | 86.532 | 63.653 | +5.15% | +1.58% | 25.86x | 15.6 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | LIGHTER/USD | 2.16 | 73.624 | 65.057 | +8.54% | -1.29% | 4.75x | 23.3 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.75013 | 71.631 | 59.261 | +0.64% | -0.53% | 3.98x | 0.4 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | FARTCOIN/USD | 0.05738 | 69.854 | 65.112 | +5.27% | -0.09% | 1.52x | 19.2 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ETH/USD | 1401.67 | 65.847 | 64.127 | +1.31% | -0.59% | 1.47x | 0.1 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | QNT/USD | 114.95 | 63.575 | 66.457 | +3.38% | +0.32% | 0.55x | 10.5 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.6175 | 63.420 | 75.018 | +11.22% | -1.92% | 0.80x | 13.0 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.06064 | 62.755 | 69.439 | +2.48% | +0.02% | 0.32x | 5.8 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.578 | 54.715 | 41.412 | +0.32% | -0.34% | 7.00x | 3.6 | 2026-12-15T18:38:50.639786+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.918 | 0.09874 | +1.22% | 0.87x |
| 2 | HYPE/USD | 86.317 | 63.85 | +0.42% | 1.74x |
| 3 | PEARL/USD | 75.018 | 1.6175 | -1.92% | 0.80x |
| 4 | STRK/USD | 74.632 | 0.04519 | +1.62% | 1.53x |
| 5 | LINK/USD | 69.439 | 7.06064 | +0.02% | 0.32x |
| 6 | QNT/USD | 66.457 | 114.95 | +0.32% | 0.55x |
| 7 | FARTCOIN/USD | 65.112 | 0.05738 | -0.09% | 1.52x |
| 8 | LIGHTER/USD | 65.057 | 2.16 | -1.29% | 4.75x |
| 9 | ETH/USD | 64.127 | 1401.67 | -0.59% | 1.47x |
| 10 | CRV/USD | 63.653 | 0.1226 | +1.58% | 25.86x |
| 11 | XRP/USD | 59.261 | 0.75013 | -0.53% | 3.98x |
| 12 | AVAX/USD | 41.412 | 5.578 | -0.34% | 7.00x |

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

- Persisted scans: 4280; predictions: 41272; observations: 2588341.
- Matured sampled outcomes across 1/6/24/48h: 122189; gap abstentions: 38135. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49616545402 · **Generation:** 4280 · **Legacy run:** 49616545402
**Main quote time:** 2026-12-15T18:38:59.510223+00:00 · **Legacy report time:** 2026-12-15T18:39:28.152887+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09874 | 98.75 | +1.22% | 0.87x | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.85 | 95.87 | +0.42% | 1.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.04519 | 88.05 | +1.62% | 1.53x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 4 | CRV/USD ⭐ | 0.1226 | 86.53 | +1.58% | 25.86x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 5 | LIGHTER/USD | 2.16 | 73.62 | -1.29% | 4.75x | MODERATE 57/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | XRP/USD | 0.75013 | 71.63 | -0.53% | 3.98x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | FARTCOIN/USD | 0.05738 | 69.85 | -0.09% | 1.52x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 8 | ETH/USD | 1401.67 | 65.85 | -0.59% | 1.47x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | QNT/USD | 114.95 | 63.58 | +0.32% | 0.55x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 10 | PEARL/USD | 1.6175 | 63.42 | -1.92% | 0.80x | WEAK 32/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | LINK/USD | 7.06064 | 62.76 | +0.02% | 0.32x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.578 | 54.71 | -0.34% | 7.00x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.84 | 94.85 | +0.42% | 1.74x | 17436 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04538 | 86.11 | +1.62% | 1.53x | 10347 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | CRV/USD ⭐ | 0.12219 | 85.93 | +1.58% | 25.86x | 4689 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, STRK/USD, CRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

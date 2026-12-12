# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T19:55:38.909902+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49018482309
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81ee8810c6948ec679fec24a71cea402469ab14d (atomic ledger/results publication)
**Ledger generation:** 3933 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.82651 | 79.169 | 84.652 | +7.62% | -0.62% | 0.76x | 9.6 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 2 | SOL/USD | 57.61 | 73.584 | 58.042 | +0.56% | +0.35% | 2.38x | 1.7 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 39.81 | 69.642 | 74.566 | +2.97% | -0.18% | 0.60x | 2.5 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1463.02 | 65.459 | 61.836 | +0.98% | +0.13% | 1.30x | 0.1 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 148 | 64.432 | 47.233 | +0.87% | +0.44% | 8.51x | 4.7 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78089 | 63.737 | 61.085 | +0.88% | +0.21% | 1.16x | 0.1 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 725.08 | 63.261 | 61.637 | +1.14% | +0.31% | 1.01x | 2.6 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 8 | JUP/USD | 0.2043 | 62.662 | 58.042 | +4.60% | +1.78% | 0.57x | 14.2 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | XBT/USD | 47751.5 | 62.652 | 67.202 | +1.74% | +0.14% | 0.48x | 0.0 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04701 | 56.731 | 39.488 | +0.81% | +0.45% | 4.80x | 4.3 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 11 | UNI/USD | 3.8025 | 53.886 | 40.756 | +0.82% | +0.26% | 2.18x | 3.4 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.734 | 53.605 | 44.754 | +0.95% | +0.19% | 1.79x | 3.5 | 2026-12-12T19:55:32.800240+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 84.652 | 0.82651 | -0.62% | 0.76x |
| 2 | LTC/USD | 74.566 | 39.81 | -0.18% | 0.60x |
| 3 | XBT/USD | 67.202 | 47751.5 | +0.14% | 0.48x |
| 4 | ETH/USD | 61.836 | 1463.02 | +0.13% | 1.30x |
| 5 | ZEC/USD | 61.637 | 725.08 | +0.31% | 1.01x |
| 6 | XRP/USD | 61.085 | 0.78089 | +0.21% | 1.16x |
| 7 | SOL/USD | 58.042 | 57.61 | +0.35% | 2.38x |
| 8 | JUP/USD | 58.042 | 0.2043 | +1.78% | 0.57x |
| 9 | TAO/USD | 47.233 | 148 | +0.44% | 8.51x |
| 10 | AVAX/USD | 44.754 | 5.734 | +0.19% | 1.79x |
| 11 | UNI/USD | 40.756 | 3.8025 | +0.26% | 2.18x |
| 12 | HBAR/USD | 39.488 | 0.04701 | +0.45% | 4.80x |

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

- Persisted scans: 3933; predictions: 37433; observations: 2380022.
- Matured sampled outcomes across 1/6/24/48h: 108857; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 865 (sampled only; not a success-rate estimate).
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

**Writer:** 49018482309 · **Generation:** 3933 · **Legacy run:** 49018482309
**Main quote time:** 2026-12-12T19:55:38.909902+00:00 · **Legacy report time:** 2026-12-12T19:56:21.832680+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.82651 | 79.17 | -0.62% | 0.76x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 2 | SOL/USD ⭐ | 57.61 | 73.58 | +0.35% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 39.81 | 69.64 | -0.18% | 0.60x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD ⭐ | 1463.02 | 65.46 | +0.13% | 1.30x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 148 | 64.43 | +0.44% | 8.51x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78089 | 63.74 | +0.21% | 1.16x | STRONG 77/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD ⭐ | 725.08 | 63.26 | +0.31% | 1.01x | STRONG 77/100 | HIGH 62/100 | Watch |
| 8 | JUP/USD | 0.2043 | 62.66 | +1.78% | 0.57x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 9 | XBT/USD | 47751.5 | 62.65 | +0.14% | 0.48x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.04701 | 56.73 | +0.45% | 4.80x | STRONG 83/100 | HIGH 60/100 | Watch |
| 11 | UNI/USD | 3.8025 | 53.89 | +0.26% | 2.18x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | AVAX/USD | 5.734 | 53.60 | +0.19% | 1.79x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1463.48 | 65.60 | +0.13% | 1.30x | 26428 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78123 | 64.09 | +0.21% | 1.16x | 16380 | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 57.64 | 62.43 | +0.35% | 2.38x | 27831 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 724.98 | 61.18 | +0.31% | 1.01x | 15289 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, XRP/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

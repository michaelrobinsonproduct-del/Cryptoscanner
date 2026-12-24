# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:34:39.930371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51518102996
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1df88e6741b1bfff2dcbdc5155adf7fb59983eb6 (atomic ledger/results publication)
**Ledger generation:** 5240 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.23 | 83.142 | 64.857 | +1.61% | +0.66% | 3.67x | 2.9 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1540.34 | 78.672 | 61.568 | +1.04% | +0.42% | 3.04x | 1.4 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 59.49 | 74.868 | 58.064 | +0.56% | +0.41% | 2.48x | 1.7 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 724.12 | 74.196 | 64.284 | +1.74% | +0.97% | 1.51x | 5.8 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.03701 | 70.903 | 50.024 | +1.56% | +1.18% | 4.40x | 2.7 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 47493.9 | 69.598 | 62.276 | +1.04% | +0.49% | 1.49x | 0.0 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78426 | 62.603 | 63.458 | +1.29% | +0.30% | 0.77x | 1.1 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 170.9845 | 61.961 | 60.885 | +1.31% | +0.33% | 0.94x | 6.6 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501667 | 59.841 | 61.023 | +0.86% | +0.50% | 0.63x | 0.0 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.08187 | 57.947 | 58.765 | +3.63% | +0.85% | 0.49x | 4.9 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ADA/USD | 0.128545 | 50.045 | 47.568 | +0.87% | +0.75% | 0.88x | 3.5 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.285323 | 44.681 | 42.210 | +0.35% | +0.05% | 1.22x | 0.0 | 2026-12-24T05:34:32.079328+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 64.857 | 69.23 | +0.66% | 3.67x |
| 2 | ZEC/USD | 64.284 | 724.12 | +0.97% | 1.51x |
| 3 | XRP/USD | 63.458 | 0.78426 | +0.30% | 0.77x |
| 4 | XBT/USD | 62.276 | 47493.9 | +0.49% | 1.49x |
| 5 | ETH/USD | 61.568 | 1540.34 | +0.42% | 3.04x |
| 6 | XDG/USD | 61.023 | 0.0501667 | +0.50% | 0.63x |
| 7 | TAO/USD | 60.885 | 170.9845 | +0.33% | 0.94x |
| 8 | CC/USD | 58.765 | 0.08187 | +0.85% | 0.49x |
| 9 | SOL/USD | 58.064 | 59.49 | +0.41% | 2.48x |
| 10 | NIGHT/USD | 50.024 | 0.03701 | +1.18% | 4.40x |
| 11 | ADA/USD | 47.568 | 0.128545 | +0.75% | 0.88x |
| 12 | TRX/USD | 42.210 | 0.285323 | +0.05% | 1.22x |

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

- Persisted scans: 5240; predictions: 50622; observations: 3164533.
- Matured sampled outcomes across 1/6/24/48h: 149478; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1090 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51518102996 · **Generation:** 5240 · **Legacy run:** 51518102996
**Main quote time:** 2026-12-24T05:34:39.930371+00:00 · **Legacy report time:** 2026-12-24T05:35:20.425145+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.23 | 83.14 | +0.66% | 3.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1540.34 | 78.67 | +0.42% | 3.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.49 | 74.87 | +0.41% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 724.12 | 74.20 | +0.97% | 1.51x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.03701 | 70.90 | +1.18% | 4.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 47493.9 | 69.60 | +0.49% | 1.49x | STRONG 90/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.78426 | 62.60 | +0.30% | 0.77x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 170.9845 | 61.96 | +0.33% | 0.94x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0501667 | 59.84 | +0.50% | 0.63x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.08187 | 57.95 | +0.85% | 0.49x | MODERATE 59/100 | VERY_HIGH 75/100 | Watch |
| 11 | ADA/USD | 0.128545 | 50.05 | +0.75% | 0.88x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.285323 | 44.68 | +0.05% | 1.22x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.15 | 76.95 | +0.63% | 12.32x | 11688 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47448 | 69.49 | +0.57% | 2.12x | 134294 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1538.94 | 69.17 | +0.40% | 2.19x | 42570 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78439 | 66.68 | +0.31% | 1.03x | 20610 | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD ⭐ | 723.1 | 66.32 | +0.97% | 2.24x | 37202 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD ⭐ | 0.03701 | 66.17 | +0.52% | 4.24x | 13971 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 59.43 | 56.85 | +0.37% | 1.41x | 29657 | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | ONDO/USD | 0.16415 | 55.84 | +0.42% | 2.97x | 8355 | STRONG 78/100 | HIGH 61/100 | Watch |
| 9 | PEPE/USD | 3.92e-06 | 52.99 | +0.36% | 1.84x | 3078 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, SOL/USD, ZEC/USD, NIGHT/USD, XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

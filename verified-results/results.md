# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T19:31:39.996016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52159334229
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f14c86d91d6b03fcc7f19d01701a9070e5ddffca (atomic ledger/results publication)
**Ledger generation:** 5600 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04064 | 77.123 | 79.240 | +6.00% | -0.29% | 0.94x | 12.3 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | TAO/USD | 188.2653 | 72.686 | 61.150 | +1.38% | +0.59% | 1.86x | 7.0 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.22 | 69.427 | 69.370 | +2.17% | +0.21% | 0.90x | 1.6 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1609.71 | 68.124 | 68.981 | +2.00% | +0.10% | 0.86x | 0.1 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003406 | 67.844 | 77.632 | +8.85% | -1.08% | 0.56x | 8.8 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72222 | 66.617 | 67.016 | +4.81% | -0.10% | 1.01x | 19.8 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | XMR/USD | 402.83 | 64.092 | 71.477 | +3.53% | +0.02% | 0.25x | 16.4 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 50210.9 | 63.752 | 67.951 | +1.85% | +0.16% | 0.50x | 0.0 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 70.47 | 62.873 | 58.304 | +1.41% | +0.31% | 1.30x | 1.4 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZEC/USD | 825.36 | 61.919 | 72.587 | +2.70% | -0.52% | 0.20x | 2.7 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.15598 | 58.183 | 41.187 | +1.19% | +0.40% | 7.97x | 1.3 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XRP/USD | 0.80722 | 55.277 | 57.565 | +0.39% | +0.26% | 0.64x | 0.4 | 2026-12-27T19:31:33.930417+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.240 | 0.04064 | -0.29% | 0.94x |
| 2 | PUMP/USD | 77.632 | 0.003406 | -1.08% | 0.56x |
| 3 | ZEC/USD | 72.587 | 825.36 | -0.52% | 0.20x |
| 4 | XMR/USD | 71.477 | 402.83 | +0.02% | 0.25x |
| 5 | SOL/USD | 69.370 | 61.22 | +0.21% | 0.90x |
| 6 | ETH/USD | 68.981 | 1609.71 | +0.10% | 0.86x |
| 7 | XBT/USD | 67.951 | 50210.9 | +0.16% | 0.50x |
| 8 | DGAI/USD | 67.016 | 0.72222 | -0.10% | 1.01x |
| 9 | TAO/USD | 61.150 | 188.2653 | +0.59% | 1.86x |
| 10 | HYPE/USD | 58.304 | 70.47 | +0.31% | 1.30x |
| 11 | XRP/USD | 57.565 | 0.80722 | +0.26% | 0.64x |
| 12 | ONDO/USD | 41.187 | 0.15598 | +0.40% | 7.97x |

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

- Persisted scans: 5600; predictions: 54072; observations: 3381695.
- Matured sampled outcomes across 1/6/24/48h: 164043; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52159334229 · **Generation:** 5600 · **Legacy run:** 52159334229
**Main quote time:** 2026-12-27T19:31:39.996016+00:00 · **Legacy report time:** 2026-12-27T19:32:12.415164+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04064 | 77.12 | -0.29% | 0.94x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 2 | TAO/USD ⭐ | 188.2653 | 72.69 | +0.59% | 1.86x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 61.22 | 69.43 | +0.21% | 0.90x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1609.71 | 68.12 | +0.10% | 0.86x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | PUMP/USD | 0.003406 | 67.84 | -1.08% | 0.56x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 6 | DGAI/USD | 0.72222 | 66.62 | -0.10% | 1.01x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 7 | XMR/USD | 402.83 | 64.09 | +0.02% | 0.25x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 50210.9 | 63.75 | +0.16% | 0.50x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD ⭐ | 70.47 | 62.87 | +0.31% | 1.30x | STRONG 86/100 | HIGH 55/100 | Watch |
| 10 | ZEC/USD | 825.36 | 61.92 | -0.52% | 0.20x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | ONDO/USD | 0.15598 | 58.18 | +0.40% | 7.97x | STRONG 84/100 | HIGH 60/100 | Watch |
| 12 | XRP/USD | 0.80722 | 55.28 | +0.26% | 0.64x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.47 | 64.71 | +0.31% | 1.30x | 5444 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 188.2653 | 58.76 | +0.59% | 1.86x | 13379 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

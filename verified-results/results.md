# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:46:07.990718+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47624342548
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1fd5987952b205563b142d018b2a12ad95eac81a (atomic ledger/results publication)
**Ledger generation:** 3215 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 270.81 | 119.091 | 96.305 | +9.40% | +2.41% | 2.07x | 7.4 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 60.6 | 94.583 | 76.463 | +3.18% | +0.80% | 2.41x | 1.7 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1395 | 93.722 | 90.341 | +5.05% | +0.52% | 1.08x | 0.1 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 43863.6 | 86.817 | 68.586 | +1.94% | +0.65% | 2.51x | 0.0 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | DRV/USD | 0.34869 | 86.377 | 77.151 | +5.80% | -0.00% | 1.92x | 0.3 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 58.89 | 82.665 | 82.267 | +4.14% | +0.41% | 0.84x | 3.4 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0459891 | 79.135 | 78.508 | +3.37% | +0.45% | 0.84x | 0.1 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BNB/USD | 438.44 | 79.087 | 72.121 | +3.22% | +0.61% | 1.39x | 2.1 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 149.0929 | 74.578 | 74.332 | +3.45% | +0.21% | 0.92x | 9.6 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | UNI/USD | 3.8531 | 69.028 | 72.777 | +2.89% | +0.66% | 0.30x | 4.9 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.143e-06 | 66.567 | 78.882 | +4.56% | -1.23% | 0.38x | 9.6 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.74728 | 65.212 | 63.951 | +1.38% | +0.68% | 0.79x | 1.5 | 2026-12-06T07:45:59.217885+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.305 | 270.81 | +2.41% | 2.07x |
| 2 | ETH/USD | 90.341 | 1395 | +0.52% | 1.08x |
| 3 | SOL/USD | 82.267 | 58.89 | +0.41% | 0.84x |
| 4 | PEPE/USD | 78.882 | 3.143e-06 | -1.23% | 0.38x |
| 5 | XDG/USD | 78.508 | 0.0459891 | +0.45% | 0.84x |
| 6 | DRV/USD | 77.151 | 0.34869 | -0.00% | 1.92x |
| 7 | HYPE/USD | 76.463 | 60.6 | +0.80% | 2.41x |
| 8 | TAO/USD | 74.332 | 149.0929 | +0.21% | 0.92x |
| 9 | UNI/USD | 72.777 | 3.8531 | +0.66% | 0.30x |
| 10 | BNB/USD | 72.121 | 438.44 | +0.61% | 1.39x |
| 11 | XBT/USD | 68.586 | 43863.6 | +0.65% | 2.51x |
| 12 | XRP/USD | 63.951 | 0.74728 | +0.68% | 0.79x |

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

- Persisted scans: 3215; predictions: 29541; observations: 1949851.
- Matured sampled outcomes across 1/6/24/48h: 82755; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 499 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47624342548 · **Generation:** 3215 · **Legacy run:** 47624342548
**Main quote time:** 2026-12-06T07:46:07.990718+00:00 · **Legacy report time:** 2026-12-06T07:46:33.164520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 270.81 | 119.09 | +2.41% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 60.6 | 94.58 | +0.80% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1395 | 93.72 | +0.52% | 1.08x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 43863.6 | 86.82 | +0.65% | 2.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DRV/USD | 0.34869 | 86.38 | -0.00% | 1.92x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 58.89 | 82.66 | +0.41% | 0.84x | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0459891 | 79.14 | +0.45% | 0.84x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | BNB/USD ⭐ | 438.44 | 79.09 | +0.61% | 1.39x | STRONG 95/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 149.0929 | 74.58 | +0.21% | 0.92x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | UNI/USD | 3.8531 | 69.03 | +0.66% | 0.30x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | PEPE/USD | 3.143e-06 | 66.57 | -1.23% | 0.38x | WEAK 38/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | XRP/USD | 0.74728 | 65.21 | +0.68% | 0.79x | MODERATE 63/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1394.3 | 100.00 | +0.52% | 1.08x | 98536 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 270.81 | 97.47 | +2.41% | 2.07x | 14312 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 60.54 | 93.73 | +0.80% | 2.41x | 49151 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | BNB/USD ⭐ | 438.44 | 87.32 | +0.61% | 1.39x | 14230 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 43793.4 | 81.28 | +0.65% | 2.51x | 302627 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, HYPE/USD, ETH/USD, XBT/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

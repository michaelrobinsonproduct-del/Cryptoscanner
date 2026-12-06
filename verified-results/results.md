# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T21:42:39.100692+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47705249299
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 287466d8a043370c370770e280007dd9e8cfa3f2 (atomic ledger/results publication)
**Ledger generation:** 3300 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.82 | 113.726 | 98.407 | +6.96% | +0.06% | 3.21x | 3.2 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 46589.3 | 103.458 | 99.989 | +8.28% | +0.24% | 1.23x | 0.0 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1441.8 | 99.646 | 99.965 | +8.58% | +0.02% | 0.96x | 0.1 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0492834 | 97.339 | 99.878 | +10.77% | +0.31% | 0.59x | 0.2 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 157.1264 | 94.546 | 97.494 | +9.02% | +0.06% | 0.68x | 5.0 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 34.69 | 94.102 | 97.116 | +7.60% | +0.64% | 0.38x | 5.8 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 61.79 | 92.533 | 99.191 | +9.27% | +0.11% | 0.28x | 1.6 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BNB/USD | 461.6 | 92.442 | 85.600 | +8.68% | +0.05% | 1.66x | 3.3 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | QNT/USD | 121.4 | 91.998 | 94.293 | +8.63% | +0.35% | 0.60x | 7.4 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128832 | 91.225 | 91.410 | +5.55% | -0.05% | 1.01x | 4.9 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LUNA/USD | 4.051e-05 | 91.129 | 75.395 | +9.25% | +1.25% | 1.95x | 2.5 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 12 | INJ/USD | 5.302 | 90.192 | 97.171 | +8.67% | +0.04% | 0.28x | 5.7 | 2026-12-06T21:42:32.605798+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46589.3 | +0.24% | 1.23x |
| 2 | ETH/USD | 99.965 | 1441.8 | +0.02% | 0.96x |
| 3 | XDG/USD | 99.878 | 0.0492834 | +0.31% | 0.59x |
| 4 | SOL/USD | 99.191 | 61.79 | +0.11% | 0.28x |
| 5 | HYPE/USD | 98.407 | 62.82 | +0.06% | 3.21x |
| 6 | TAO/USD | 97.494 | 157.1264 | +0.06% | 0.68x |
| 7 | INJ/USD | 97.171 | 5.302 | +0.04% | 0.28x |
| 8 | LTC/USD | 97.116 | 34.69 | +0.64% | 0.38x |
| 9 | QNT/USD | 94.293 | 121.4 | +0.35% | 0.60x |
| 10 | ADA/USD | 91.410 | 0.128832 | -0.05% | 1.01x |
| 11 | BNB/USD | 85.600 | 461.6 | +0.05% | 1.66x |
| 12 | LUNA/USD | 75.395 | 4.051e-05 | +1.25% | 1.95x |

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

- Persisted scans: 3300; predictions: 30561; observations: 2001466.
- Matured sampled outcomes across 1/6/24/48h: 86039; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 584 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47705249299 · **Generation:** 3300 · **Legacy run:** 47705249299
**Main quote time:** 2026-12-06T21:42:39.100692+00:00 · **Legacy report time:** 2026-12-06T21:43:14.335233+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.82 | 113.73 | +0.06% | 3.21x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 46589.3 | 103.46 | +0.24% | 1.23x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1441.8 | 99.65 | +0.02% | 0.96x | STRONG 70/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0492834 | 97.34 | +0.31% | 0.59x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 157.1264 | 94.55 | +0.06% | 0.68x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 34.69 | 94.10 | +0.64% | 0.38x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 61.79 | 92.53 | +0.11% | 0.28x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | BNB/USD | 461.6 | 92.44 | +0.05% | 1.66x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | QNT/USD | 121.4 | 92.00 | +0.35% | 0.60x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.128832 | 91.23 | -0.05% | 1.01x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 11 | LUNA/USD | 4.051e-05 | 91.13 | +1.25% | 1.95x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 12 | INJ/USD | 5.302 | 90.19 | +0.04% | 0.28x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.85 | 100.00 | +0.06% | 3.21x | 24979 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 46561.4 | 100.00 | +0.24% | 1.23x | 194559 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | CC/USD | 0.07312 | 91.84 | +0.11% | 2.50x | 5013 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

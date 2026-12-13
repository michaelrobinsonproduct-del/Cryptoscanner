# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T07:20:45.135656+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49080757723
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bde907733bf6bc25fb70eb26bb022df15b695a08 (atomic ledger/results publication)
**Ledger generation:** 3982 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48471.7 | 83.876 | 67.768 | +1.83% | +0.22% | 2.61x | 0.0 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.94 | 78.609 | 85.439 | +4.47% | +0.11% | 0.26x | 1.6 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0198 | 75.941 | 83.420 | +6.16% | +0.05% | 0.22x | 5.0 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ICNT/USD | 0.3055 | 72.196 | 65.899 | +7.87% | +1.82% | 0.72x | 26.2 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | LTC/USD | 40.05 | 70.452 | 57.441 | +0.53% | -0.40% | 2.84x | 2.5 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1489.25 | 70.002 | 70.210 | +2.18% | +0.20% | 0.88x | 0.1 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | VVV/USD | 23.589 | 67.300 | 74.643 | +5.93% | +0.11% | 0.21x | 10.2 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7902 | 66.569 | 66.347 | +1.68% | +0.08% | 0.98x | 0.8 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.584 | 65.716 | 72.057 | +7.40% | +0.30% | 0.21x | 14.4 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | ZEC/USD | 728.65 | 64.010 | 67.656 | +2.05% | -0.29% | 0.78x | 3.4 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | KAS/USD | 0.0237 | 63.938 | 73.373 | +6.37% | -0.25% | 0.18x | 16.9 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SOL/USD | 58.02 | 61.910 | 65.541 | +1.63% | +0.05% | 0.61x | 1.7 | 2026-12-13T07:20:37.972431+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.439 | 61.94 | +0.11% | 0.26x |
| 2 | UNI/USD | 83.420 | 4.0198 | +0.05% | 0.22x |
| 3 | VVV/USD | 74.643 | 23.589 | +0.11% | 0.21x |
| 4 | KAS/USD | 73.373 | 0.0237 | -0.25% | 0.18x |
| 5 | PIEVERSE/USD | 72.057 | 4.584 | +0.30% | 0.21x |
| 6 | ETH/USD | 70.210 | 1489.25 | +0.20% | 0.88x |
| 7 | XBT/USD | 67.768 | 48471.7 | +0.22% | 2.61x |
| 8 | ZEC/USD | 67.656 | 728.65 | -0.29% | 0.78x |
| 9 | XRP/USD | 66.347 | 0.7902 | +0.08% | 0.98x |
| 10 | ICNT/USD | 65.899 | 0.3055 | +1.82% | 0.72x |
| 11 | SOL/USD | 65.541 | 58.02 | +0.05% | 0.61x |
| 12 | LTC/USD | 57.441 | 40.05 | -0.40% | 2.84x |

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

- Persisted scans: 3982; predictions: 38012; observations: 2409520.
- Matured sampled outcomes across 1/6/24/48h: 111175; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 915 (sampled only; not a success-rate estimate).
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

**Writer:** 49080757723 · **Generation:** 3982 · **Legacy run:** 49080757723
**Main quote time:** 2026-12-13T07:20:45.135656+00:00 · **Legacy report time:** 2026-12-13T07:21:28.578483+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48471.7 | 83.88 | +0.22% | 2.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 61.94 | 78.61 | +0.11% | 0.26x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | UNI/USD | 4.0198 | 75.94 | +0.05% | 0.22x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | ICNT/USD | 0.3055 | 72.20 | +1.82% | 0.72x | MODERATE 56/100 | EXTREME 87/100 | Do nothing |
| 5 | LTC/USD | 40.05 | 70.45 | -0.40% | 2.84x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1489.25 | 70.00 | +0.20% | 0.88x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | VVV/USD | 23.589 | 67.30 | +0.11% | 0.21x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.7902 | 66.57 | +0.08% | 0.98x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | PIEVERSE/USD | 4.584 | 65.72 | +0.30% | 0.21x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 10 | ZEC/USD | 728.65 | 64.01 | -0.29% | 0.78x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | KAS/USD | 0.0237 | 63.94 | -0.25% | 0.18x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SOL/USD | 58.02 | 61.91 | +0.05% | 0.61x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48467.1 | 80.85 | +0.22% | 2.61x | 109179 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

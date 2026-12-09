# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T16:29:19.270386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48348647778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 664ee79edd3f477458e296d6e5a56f2edf265b53 (atomic ledger/results publication)
**Ledger generation:** 3564 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.42 | 105.601 | 99.212 | +6.91% | -0.41% | 1.84x | 1.6 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50636.2 | 101.473 | 99.674 | +7.07% | +0.39% | 0.98x | 0.7 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1511.75 | 89.163 | 95.096 | +5.84% | -0.35% | 0.58x | 1.5 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LTC/USD | 36.39 | 83.855 | 81.301 | +4.15% | +0.05% | 1.23x | 5.5 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.78458 | 81.252 | 75.136 | +6.36% | +1.23% | 1.00x | 29.7 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SOL/USD | 62.26 | 77.858 | 83.656 | +4.32% | +0.02% | 0.41x | 3.2 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.81685 | 74.393 | 79.424 | +3.59% | -0.16% | 0.57x | 1.5 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XMR/USD | 359.32 | 72.529 | 73.214 | +3.60% | +0.88% | 0.49x | 13.9 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ZEC/USD | 773.37 | 70.941 | 56.057 | +0.47% | +0.21% | 2.38x | 4.5 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PAXG/USD | 3758.79 | 69.111 | 54.472 | +0.79% | -0.07% | 7.52x | 1.2 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 462.57 | 67.948 | 62.350 | +3.73% | +0.09% | 1.51x | 2.6 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AERO/USD | 0.3376 | 67.686 | 71.315 | +8.24% | -0.50% | 0.89x | 14.8 | 2026-12-09T16:29:12.985483+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.674 | 50636.2 | +0.39% | 0.98x |
| 2 | HYPE/USD | 99.212 | 63.42 | -0.41% | 1.84x |
| 3 | ETH/USD | 95.096 | 1511.75 | -0.35% | 0.58x |
| 4 | SOL/USD | 83.656 | 62.26 | +0.02% | 0.41x |
| 5 | LTC/USD | 81.301 | 36.39 | +0.05% | 1.23x |
| 6 | XRP/USD | 79.424 | 0.81685 | -0.16% | 0.57x |
| 7 | DGAI/USD | 75.136 | 0.78458 | +1.23% | 1.00x |
| 8 | XMR/USD | 73.214 | 359.32 | +0.88% | 0.49x |
| 9 | AERO/USD | 71.315 | 0.3376 | -0.50% | 0.89x |
| 10 | BNB/USD | 62.350 | 462.57 | +0.09% | 1.51x |
| 11 | ZEC/USD | 56.057 | 773.37 | +0.21% | 2.38x |
| 12 | PAXG/USD | 54.472 | 3758.79 | -0.07% | 7.52x |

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

- Persisted scans: 3564; predictions: 33496; observations: 2159843.
- Matured sampled outcomes across 1/6/24/48h: 94051; gap abstentions: 36289. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48348647778 · **Generation:** 3564 · **Legacy run:** 48348647778
**Main quote time:** 2026-12-09T16:29:19.270386+00:00 · **Legacy report time:** 2026-12-09T16:29:50.416669+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.42 | 105.60 | -0.41% | 1.84x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 50636.2 | 101.47 | +0.39% | 0.98x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1511.75 | 89.16 | -0.35% | 0.58x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | LTC/USD ⭐ | 36.39 | 83.86 | +0.05% | 1.23x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD | 0.78458 | 81.25 | +1.23% | 1.00x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 6 | SOL/USD | 62.26 | 77.86 | +0.02% | 0.41x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.81685 | 74.39 | -0.16% | 0.57x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 8 | XMR/USD | 359.32 | 72.53 | +0.88% | 0.49x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 9 | ZEC/USD | 773.37 | 70.94 | +0.21% | 2.38x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 10 | PAXG/USD | 3758.79 | 69.11 | -0.07% | 7.52x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD ⭐ | 462.57 | 67.95 | +0.09% | 1.51x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | AERO/USD | 0.3376 | 67.69 | -0.50% | 0.89x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.41 | 90.08 | +0.05% | 1.23x | 13407 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | BNB/USD ⭐ | 462.73 | 78.64 | +0.09% | 1.51x | 3943 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

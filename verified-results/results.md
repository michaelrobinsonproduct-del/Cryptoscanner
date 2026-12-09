# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T14:34:46.434337+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48324475007
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6cff94afd4c2f81bc58ced379d6d0ef3197e7031 (atomic ledger/results publication)
**Ledger generation:** 3554 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.76 | 95.324 | 96.862 | +7.48% | -0.02% | 0.85x | 6.3 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 49834.5 | 90.874 | 90.577 | +5.37% | -0.13% | 1.10x | 4.1 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.07821 | 89.939 | 84.526 | +11.17% | +1.61% | 0.74x | 15.3 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1490.97 | 87.451 | 83.862 | +4.38% | +0.03% | 1.35x | 3.6 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | APE/USD | 0.04475 | 85.583 | 69.466 | +11.12% | +0.22% | 17.20x | 15.6 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.48043 | 85.582 | 72.338 | +2.95% | -0.35% | 3.06x | 6.6 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 62.2 | 83.858 | 83.754 | +4.22% | -0.35% | 1.19x | 1.6 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 8 | CC/USD | 0.07199 | 77.234 | 72.281 | +6.10% | +0.38% | 1.31x | 11.1 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 9 | LTC/USD | 36 | 76.042 | 72.073 | +3.03% | +0.00% | 1.40x | 8.3 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | GBP/USD | 1.30569 | 71.522 | 56.942 | +0.32% | +0.05% | 2.43x | 0.6 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.81219 | 69.832 | 73.620 | +3.00% | -0.15% | 0.69x | 4.8 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ANTS/USD | 0.3189 | 64.508 | 69.381 | +5.81% | -0.19% | 0.61x | 12.5 | 2026-12-09T14:34:38.140696+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 96.862 | 63.76 | -0.02% | 0.85x |
| 2 | XBT/USD | 90.577 | 49834.5 | -0.13% | 1.10x |
| 3 | TRUST/USD | 84.526 | 0.07821 | +1.61% | 0.74x |
| 4 | ETH/USD | 83.862 | 1490.97 | +0.03% | 1.35x |
| 5 | SOL/USD | 83.754 | 62.2 | -0.35% | 1.19x |
| 6 | XRP/USD | 73.620 | 0.81219 | -0.15% | 0.69x |
| 7 | LINK/USD | 72.338 | 7.48043 | -0.35% | 3.06x |
| 8 | CC/USD | 72.281 | 0.07199 | +0.38% | 1.31x |
| 9 | LTC/USD | 72.073 | 36 | +0.00% | 1.40x |
| 10 | APE/USD | 69.466 | 0.04475 | +0.22% | 17.20x |
| 11 | ANTS/USD | 69.381 | 0.3189 | -0.19% | 0.61x |
| 12 | GBP/USD | 56.942 | 1.30569 | +0.05% | 2.43x |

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

- Persisted scans: 3554; predictions: 33376; observations: 2153874.
- Matured sampled outcomes across 1/6/24/48h: 93787; gap abstentions: 36145. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48324475007 · **Generation:** 3554 · **Legacy run:** 48324475007
**Main quote time:** 2026-12-09T14:34:46.434337+00:00 · **Legacy report time:** 2026-12-09T14:35:16.845744+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.76 | 95.32 | -0.02% | 0.85x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD ⭐ | 49834.5 | 90.87 | -0.13% | 1.10x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 3 | TRUST/USD | 0.07821 | 89.94 | +1.61% | 0.74x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD ⭐ | 1490.97 | 87.45 | +0.03% | 1.35x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | APE/USD | 0.04475 | 85.58 | +0.22% | 17.20x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 6 | LINK/USD | 7.48043 | 85.58 | -0.35% | 3.06x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 62.2 | 83.86 | -0.35% | 1.19x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 8 | CC/USD ⭐ | 0.07199 | 77.23 | +0.38% | 1.31x | STRONG 89/100 | HIGH 66/100 | Watch |
| 9 | LTC/USD | 36 | 76.04 | +0.00% | 1.40x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | GBP/USD | 1.30569 | 71.52 | +0.05% | 2.43x | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.81219 | 69.83 | -0.15% | 0.69x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ANTS/USD | 0.3189 | 64.51 | -0.19% | 0.61x | WEAK 32/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49718.7 | 97.07 | +0.61% | 1.48x | 147445 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1487.34 | 96.88 | +0.91% | 1.93x | 48726 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.002474 | 83.17 | +0.77% | 3.64x | 2574 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07197 | 81.54 | +1.04% | 1.37x | 4173 | STRONG 96/100 | HIGH 60/100 | Watch |
| 5 | ADA/USD | 0.130902 | 75.96 | +0.66% | 1.42x | 7698 | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | ONDO/USD | 0.23609 | 75.06 | +0.21% | 1.05x | 4722 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:20:18.503084+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48174208560
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** debfcee1ecb958d212a04a4325567ba7b07af4a9 (atomic ledger/results publication)
**Ledger generation:** 3460 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 345.28 | 89.962 | 93.770 | +9.32% | +0.11% | 0.56x | 12.5 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.2952 | 75.539 | 73.297 | +7.15% | +0.20% | 1.12x | 10.2 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9492 | 74.335 | 58.469 | +0.74% | +0.17% | 6.82x | 3.4 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.34 | 72.632 | 72.214 | +2.70% | +0.10% | 0.99x | 3.4 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.706 | 70.661 | 53.902 | +2.50% | +0.35% | 4.38x | 5.3 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 763.35 | 70.565 | 76.990 | +3.21% | -0.05% | 0.38x | 0.9 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.71e-06 | 63.273 | 69.004 | +3.34% | +0.00% | 0.43x | 2.7 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79151 | 58.273 | 59.127 | +0.60% | +0.15% | 0.84x | 0.1 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 59.89 | 58.100 | 63.522 | +1.34% | +0.17% | 0.37x | 1.7 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 35.32 | 57.193 | 59.379 | +0.83% | +0.34% | 0.61x | 2.8 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.048748 | 53.946 | 57.897 | +0.43% | +0.21% | 0.50x | 0.2 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | QNT/USD | 119.94 | 42.572 | 45.069 | +1.33% | -0.16% | 0.83x | 6.7 | 2026-12-08T22:20:09.944874+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.770 | 345.28 | +0.11% | 0.56x |
| 2 | ZEC/USD | 76.990 | 763.35 | -0.05% | 0.38x |
| 3 | ANTS/USD | 73.297 | 0.2952 | +0.20% | 1.12x |
| 4 | HYPE/USD | 72.214 | 59.34 | +0.10% | 0.99x |
| 5 | PEPE/USD | 69.004 | 3.71e-06 | +0.00% | 0.43x |
| 6 | SOL/USD | 63.522 | 59.89 | +0.17% | 0.37x |
| 7 | LTC/USD | 59.379 | 35.32 | +0.34% | 0.61x |
| 8 | XRP/USD | 59.127 | 0.79151 | +0.15% | 0.84x |
| 9 | NEAR/USD | 58.469 | 2.9492 | +0.17% | 6.82x |
| 10 | XDG/USD | 57.897 | 0.048748 | +0.21% | 0.50x |
| 11 | AVAX/USD | 53.902 | 5.706 | +0.35% | 4.38x |
| 12 | QNT/USD | 45.069 | 119.94 | -0.16% | 0.83x |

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

- Persisted scans: 3460; predictions: 32435; observations: 2097921.
- Matured sampled outcomes across 1/6/24/48h: 91999; gap abstentions: 35010. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48174208560 · **Generation:** 3460 · **Legacy run:** 48174208560
**Main quote time:** 2026-12-08T22:20:18.503084+00:00 · **Legacy report time:** 2026-12-08T22:20:46.081009+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 345.28 | 89.96 | +0.11% | 0.56x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.2952 | 75.54 | +0.20% | 1.12x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | NEAR/USD | 2.9492 | 74.33 | +0.17% | 6.82x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 59.34 | 72.63 | +0.10% | 0.99x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 5 | AVAX/USD ⭐ | 5.706 | 70.66 | +0.35% | 4.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD | 763.35 | 70.56 | -0.05% | 0.38x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | PEPE/USD | 3.71e-06 | 63.27 | +0.00% | 0.43x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.79151 | 58.27 | +0.15% | 0.84x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 59.89 | 58.10 | +0.17% | 0.37x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 35.32 | 57.19 | +0.34% | 0.61x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.048748 | 53.95 | +0.21% | 0.50x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | QNT/USD | 119.94 | 42.57 | -0.16% | 0.83x | WEAK 26/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04073 | 74.84 | +0.82% | 1.17x | 8317 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.702 | 73.57 | +0.35% | 4.38x | 3281 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ANTS/USD ⭐ | 0.2952 | 73.13 | +0.20% | 1.12x | 11761 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ANTS/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

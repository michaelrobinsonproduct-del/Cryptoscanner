# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T15:20:29.023324+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48990188414
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a6e4eb756a0f2566286c17969a058bd89178899 (atomic ledger/results publication)
**Ledger generation:** 3912 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 734.1 | 84.004 | 70.870 | +2.39% | -0.37% | 6.83x | 1.8 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.85061 | 80.308 | 71.856 | +10.75% | +1.58% | 1.06x | 36.2 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XBT/USD | 48074.3 | 70.288 | 72.016 | +2.43% | -0.03% | 0.84x | 0.0 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1473.34 | 69.505 | 66.823 | +1.69% | +0.00% | 1.27x | 0.1 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.799 | 68.962 | 53.012 | +2.10% | +0.19% | 19.15x | 5.2 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5852 | 68.527 | 54.295 | +1.39% | -0.15% | 3.73x | 1.7 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TAO/USD | 148.2664 | 66.063 | 53.586 | +1.05% | -0.50% | 7.82x | 4.7 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 39.51 | 63.246 | 67.858 | +2.20% | -0.25% | 0.67x | 5.1 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FLR/USD | 0.004266 | 60.648 | 69.650 | +6.30% | -0.70% | 0.45x | 11.7 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.78393 | 59.171 | 63.452 | +1.27% | -0.10% | 0.62x | 0.9 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 57.98 | 57.828 | 62.568 | +1.20% | -0.17% | 0.61x | 1.7 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 60.02 | 57.381 | 56.625 | +0.35% | -0.32% | 1.23x | 1.7 | 2026-12-12T15:20:22.415419+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 72.016 | 48074.3 | -0.03% | 0.84x |
| 2 | DGAI/USD | 71.856 | 0.85061 | +1.58% | 1.06x |
| 3 | ZEC/USD | 70.870 | 734.1 | -0.37% | 6.83x |
| 4 | FLR/USD | 69.650 | 0.004266 | -0.70% | 0.45x |
| 5 | LTC/USD | 67.858 | 39.51 | -0.25% | 0.67x |
| 6 | ETH/USD | 66.823 | 1473.34 | +0.00% | 1.27x |
| 7 | XRP/USD | 63.452 | 0.78393 | -0.10% | 0.62x |
| 8 | SOL/USD | 62.568 | 57.98 | -0.17% | 0.61x |
| 9 | HYPE/USD | 56.625 | 60.02 | -0.32% | 1.23x |
| 10 | SUI/USD | 54.295 | 0.5852 | -0.15% | 3.73x |
| 11 | TAO/USD | 53.586 | 148.2664 | -0.50% | 7.82x |
| 12 | AVAX/USD | 53.012 | 5.799 | +0.19% | 19.15x |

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

- Persisted scans: 3912; predictions: 37181; observations: 2367397.
- Matured sampled outcomes across 1/6/24/48h: 107838; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 835 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48990188414 · **Generation:** 3912 · **Legacy run:** 48990188414
**Main quote time:** 2026-12-12T15:20:29.023324+00:00 · **Legacy report time:** 2026-12-12T15:21:12.099563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 734.1 | 84.00 | -0.37% | 6.83x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.85061 | 80.31 | +1.58% | 1.06x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 3 | XBT/USD | 48074.3 | 70.29 | -0.03% | 0.84x | WEAK 40/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1473.34 | 69.51 | +0.00% | 1.27x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 5 | AVAX/USD ⭐ | 5.799 | 68.96 | +0.19% | 19.15x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.5852 | 68.53 | -0.15% | 3.73x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD | 148.2664 | 66.06 | -0.50% | 7.82x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 39.51 | 63.25 | -0.25% | 0.67x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | FLR/USD | 0.004266 | 60.65 | -0.70% | 0.45x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 10 | XRP/USD | 0.78393 | 59.17 | -0.10% | 0.62x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 57.98 | 57.83 | -0.17% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 60.02 | 57.38 | -0.32% | 1.23x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD | 1.96 | 69.53 | +0.98% | 4.56x | 1187 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.805 | 64.77 | +0.19% | 19.15x | 4467 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

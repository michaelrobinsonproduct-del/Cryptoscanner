# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T07:19:13.782599+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46372210370
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 579d5e88f19afb29be81842c63680f4981e8ae57 (atomic ledger/results publication)
**Ledger generation:** 2413 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.542e-06 | 72.260 | 56.414 | +2.05% | +0.17% | 3.71x | 5.6 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1668.86 | 70.356 | 61.029 | +0.87% | -0.02% | 1.94x | 0.1 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.23 | 62.671 | 67.856 | +2.05% | +0.27% | 0.35x | 3.0 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 763.3 | 59.838 | 65.115 | +1.72% | +0.23% | 0.36x | 3.8 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 71.96 | 57.060 | 60.587 | +0.90% | +0.04% | 0.63x | 1.4 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 3.0049 | 55.843 | 64.540 | +1.72% | +0.15% | 0.05x | 5.0 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.94585 | 54.948 | 60.941 | +0.86% | -0.01% | 0.41x | 0.2 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6605 | 53.929 | 58.715 | +0.75% | +0.12% | 0.46x | 3.0 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | QNT/USD | 136.53 | 53.297 | 38.370 | +0.36% | -0.01% | 19.09x | 5.9 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.057878 | 50.609 | 58.545 | +0.77% | +0.15% | 0.13x | 2.2 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.144852 | 42.306 | 49.483 | +0.50% | +0.13% | 0.22x | 4.5 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BCH/USD | 211.51 | 38.666 | 42.916 | +0.62% | +0.33% | 0.41x | 3.3 | 2026-11-30T07:19:06.425012+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 67.856 | 67.23 | +0.27% | 0.35x |
| 2 | ZEC/USD | 65.115 | 763.3 | +0.23% | 0.36x |
| 3 | NEAR/USD | 64.540 | 3.0049 | +0.15% | 0.05x |
| 4 | ETH/USD | 61.029 | 1668.86 | -0.02% | 1.94x |
| 5 | XRP/USD | 60.941 | 0.94585 | -0.01% | 0.41x |
| 6 | SOL/USD | 60.587 | 71.96 | +0.04% | 0.63x |
| 7 | SUI/USD | 58.715 | 0.6605 | +0.12% | 0.46x |
| 8 | XDG/USD | 58.545 | 0.057878 | +0.15% | 0.13x |
| 9 | PEPE/USD | 56.414 | 3.542e-06 | +0.17% | 3.71x |
| 10 | ADA/USD | 49.483 | 0.144852 | +0.13% | 0.22x |
| 11 | BCH/USD | 42.916 | 211.51 | +0.33% | 0.41x |
| 12 | QNT/USD | 38.370 | 136.53 | -0.01% | 19.09x |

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

- Persisted scans: 2413; predictions: 21303; observations: 1461929.
- Matured sampled outcomes across 1/6/24/48h: 54914; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 180 (sampled only; not a success-rate estimate).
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

**Writer:** 46372210370 · **Generation:** 2413 · **Legacy run:** 46372210370
**Main quote time:** 2026-11-30T07:19:13.782599+00:00 · **Legacy report time:** 2026-11-30T07:20:05.404142+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.542e-06 | 72.26 | +0.17% | 3.71x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1668.86 | 70.36 | -0.02% | 1.94x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 67.23 | 62.67 | +0.27% | 0.35x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 763.3 | 59.84 | +0.23% | 0.36x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD ⭐ | 71.96 | 57.06 | +0.04% | 0.63x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 3.0049 | 55.84 | +0.15% | 0.05x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.94585 | 54.95 | -0.01% | 0.41x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD ⭐ | 0.6605 | 53.93 | +0.12% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | QNT/USD | 136.53 | 53.30 | -0.01% | 19.09x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.057878 | 50.61 | +0.15% | 0.13x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.144852 | 42.31 | +0.13% | 0.22x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 12 | BCH/USD | 211.51 | 38.67 | +0.33% | 0.41x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.543e-06 | 68.14 | +0.20% | 3.86x | 7776 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6605 | 60.97 | +0.09% | 2.45x | 6404 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD | 0.01155 | 60.74 | +0.52% | 32.84x | 5201 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 4 | SOL/USD ⭐ | 71.95 | 60.27 | +0.07% | 1.06x | 38556 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, SOL/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:29:18.222577+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46381438322
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 518ce1826bbce52201e7a7852ac4aa7bc2823521 (atomic ledger/results publication)
**Ledger generation:** 2420 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 752.34 | 66.685 | 54.864 | +0.26% | -0.64% | 2.69x | 3.9 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0576491 | 66.596 | 54.631 | +0.37% | -0.61% | 4.65x | 0.3 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XCN/USD | 0.00314 | 66.049 | 65.503 | +6.80% | +1.29% | 0.41x | 32.1 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | RE/USD | 0.21367 | 59.721 | 64.003 | +7.67% | -3.86% | 5.27x | 23.9 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.94023 | 54.812 | 56.798 | +0.26% | -0.39% | 1.00x | 0.1 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.122346 | 51.161 | 47.860 | +0.27% | -0.05% | 1.36x | 0.7 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.514e-06 | 50.296 | 50.586 | +1.24% | -0.54% | 1.24x | 2.8 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | AERO/USD | 0.3854 | 49.233 | 39.803 | +1.53% | -0.52% | 2.20x | 5.2 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9726 | 47.954 | 59.216 | +0.63% | -0.71% | 0.23x | 0.3 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 66.36 | 45.473 | 58.594 | +0.73% | -0.93% | 0.15x | 3.0 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6394 | 42.344 | 39.823 | +1.38% | -0.30% | 1.40x | 4.7 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 12 | BCH/USD | 210.83 | 31.322 | 39.986 | +0.29% | -0.43% | 0.35x | 3.3 | 2026-11-30T08:29:09.507351+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XCN/USD | 65.503 | 0.00314 | +1.29% | 0.41x |
| 2 | RE/USD | 64.003 | 0.21367 | -3.86% | 5.27x |
| 3 | NEAR/USD | 59.216 | 2.9726 | -0.71% | 0.23x |
| 4 | HYPE/USD | 58.594 | 66.36 | -0.93% | 0.15x |
| 5 | XRP/USD | 56.798 | 0.94023 | -0.39% | 1.00x |
| 6 | ZEC/USD | 54.864 | 752.34 | -0.64% | 2.69x |
| 7 | XDG/USD | 54.631 | 0.0576491 | -0.61% | 4.65x |
| 8 | PEPE/USD | 50.586 | 3.514e-06 | -0.54% | 1.24x |
| 9 | XLM/USD | 47.860 | 0.122346 | -0.05% | 1.36x |
| 10 | BCH/USD | 39.986 | 210.83 | -0.43% | 0.35x |
| 11 | DOT/USD | 39.823 | 0.6394 | -0.30% | 1.40x |
| 12 | AERO/USD | 39.803 | 0.3854 | -0.52% | 2.20x |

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

- Persisted scans: 2420; predictions: 21387; observations: 1466192.
- Matured sampled outcomes across 1/6/24/48h: 55153; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 185 (sampled only; not a success-rate estimate).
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

**Writer:** 46381438322 · **Generation:** 2420 · **Legacy run:** 46381438322
**Main quote time:** 2026-11-30T08:29:18.222577+00:00 · **Legacy report time:** 2026-11-30T08:30:10.492877+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 752.34 | 66.68 | -0.64% | 2.69x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0576491 | 66.60 | -0.61% | 4.65x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | XCN/USD | 0.00314 | 66.05 | +1.29% | 0.41x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 4 | RE/USD | 0.21367 | 59.72 | -3.86% | 5.27x | MODERATE 50/100 | EXTREME 89/100 | Do nothing |
| 5 | XRP/USD | 0.94023 | 54.81 | -0.39% | 1.00x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | XLM/USD | 0.122346 | 51.16 | -0.05% | 1.36x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.514e-06 | 50.30 | -0.54% | 1.24x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | AERO/USD | 0.3854 | 49.23 | -0.52% | 2.20x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | NEAR/USD | 2.9726 | 47.95 | -0.71% | 0.23x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HYPE/USD | 66.36 | 45.47 | -0.93% | 0.15x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD ⭐ | 0.6394 | 42.34 | -0.30% | 1.40x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 12 | BCH/USD | 210.83 | 31.32 | -0.43% | 0.35x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.6396 | 53.64 | +0.11% | 1.25x | 8088 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

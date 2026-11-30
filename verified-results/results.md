# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T07:05:47.020503+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46370340220
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fb8e5e7de643706804f06be17203a724d9ff927c (atomic ledger/results publication)
**Ledger generation:** 2412 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.94624 | 76.058 | 61.285 | +0.91% | -0.05% | 3.03x | 0.1 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 71.89 | 74.413 | 59.899 | +0.80% | -0.10% | 2.89x | 1.4 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0577822 | 73.412 | 58.448 | +0.60% | -0.01% | 5.29x | 0.1 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.18 | 60.685 | 67.325 | +1.97% | -0.07% | 0.37x | 3.0 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1669.25 | 60.581 | 61.194 | +0.89% | -0.12% | 1.00x | 0.1 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9949 | 55.655 | 62.997 | +1.38% | -0.13% | 0.33x | 3.3 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 760.74 | 53.827 | 62.786 | +1.38% | -0.43% | 0.32x | 3.7 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | QNT/USD | 136.63 | 53.709 | 39.623 | +0.43% | -0.18% | 11.39x | 4.4 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6599 | 52.842 | 58.833 | +0.66% | -0.06% | 0.43x | 1.5 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.536e-06 | 52.049 | 56.596 | +1.87% | +0.06% | 0.52x | 2.8 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | POL/USD | 0.07591 | 49.169 | 33.443 | +0.56% | +0.15% | 5.08x | 4.0 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BCH/USD | 211.08 | 47.203 | 40.980 | +0.41% | +0.38% | 1.43x | 4.3 | 2026-11-30T07:05:38.786457+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 67.325 | 67.18 | -0.07% | 0.37x |
| 2 | NEAR/USD | 62.997 | 2.9949 | -0.13% | 0.33x |
| 3 | ZEC/USD | 62.786 | 760.74 | -0.43% | 0.32x |
| 4 | XRP/USD | 61.285 | 0.94624 | -0.05% | 3.03x |
| 5 | ETH/USD | 61.194 | 1669.25 | -0.12% | 1.00x |
| 6 | SOL/USD | 59.899 | 71.89 | -0.10% | 2.89x |
| 7 | SUI/USD | 58.833 | 0.6599 | -0.06% | 0.43x |
| 8 | XDG/USD | 58.448 | 0.0577822 | -0.01% | 5.29x |
| 9 | PEPE/USD | 56.596 | 3.536e-06 | +0.06% | 0.52x |
| 10 | BCH/USD | 40.980 | 211.08 | +0.38% | 1.43x |
| 11 | QNT/USD | 39.623 | 136.63 | -0.18% | 11.39x |
| 12 | POL/USD | 33.443 | 0.07591 | +0.15% | 5.08x |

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

- Persisted scans: 2412; predictions: 21291; observations: 1461320.
- Matured sampled outcomes across 1/6/24/48h: 54879; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 179 (sampled only; not a success-rate estimate).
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

**Writer:** 46370340220 · **Generation:** 2412 · **Legacy run:** 46370340220
**Main quote time:** 2026-11-30T07:05:47.020503+00:00 · **Legacy report time:** 2026-11-30T07:06:38.521955+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.94624 | 76.06 | -0.05% | 3.03x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 71.89 | 74.41 | -0.10% | 2.89x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0577822 | 73.41 | -0.01% | 5.29x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 67.18 | 60.68 | -0.07% | 0.37x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD | 1669.25 | 60.58 | -0.12% | 1.00x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.9949 | 55.65 | -0.13% | 0.33x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ZEC/USD | 760.74 | 53.83 | -0.43% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | QNT/USD | 136.63 | 53.71 | -0.18% | 11.39x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6599 | 52.84 | -0.06% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.536e-06 | 52.05 | +0.06% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | POL/USD | 0.07591 | 49.17 | +0.15% | 5.08x | STRONG 70/100 | HIGH 67/100 | Watch |
| 12 | BCH/USD | 211.08 | 47.20 | +0.38% | 1.43x | MODERATE 69/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

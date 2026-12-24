# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T19:09:58.655146+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51649386415
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4295d8479a0577a979130a0b9b1565df7b4c602a (atomic ledger/results publication)
**Ledger generation:** 5303 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 753.38 | 83.881 | 92.109 | +5.85% | -1.10% | 0.72x | 7.7 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002987 | 82.111 | 86.724 | +6.98% | -0.07% | 0.57x | 10.1 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79994 | 76.892 | 77.395 | +3.32% | -0.10% | 1.00x | 1.6 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 48371 | 69.323 | 75.338 | +2.91% | -0.26% | 0.53x | 0.0 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XLM/USD | 0.117594 | 65.520 | 60.587 | +2.07% | -0.15% | 1.57x | 3.4 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CC/USD | 0.08241 | 64.858 | 61.540 | +4.32% | +0.62% | 1.02x | 7.3 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 7 | WLFI/USD | 0.0069 | 62.003 | 64.758 | +5.83% | +0.00% | 0.72x | 14.6 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | SOL/USD | 59.86 | 59.897 | 61.612 | +1.18% | -0.22% | 0.94x | 3.3 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | VVV/USD | 33.076 | 57.681 | 65.821 | +2.09% | -0.12% | 0.25x | 7.6 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ALGO/USD | 0.11143 | 56.240 | 63.935 | +2.38% | -0.19% | 0.32x | 7.2 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1537.03 | 54.726 | 60.600 | +0.82% | -0.19% | 0.51x | 0.3 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 68.35 | 54.078 | 55.797 | +0.32% | +0.07% | 0.79x | 2.9 | 2026-12-24T19:09:50.907251+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 92.109 | 753.38 | -1.10% | 0.72x |
| 2 | PUMP/USD | 86.724 | 0.002987 | -0.07% | 0.57x |
| 3 | XRP/USD | 77.395 | 0.79994 | -0.10% | 1.00x |
| 4 | XBT/USD | 75.338 | 48371 | -0.26% | 0.53x |
| 5 | VVV/USD | 65.821 | 33.076 | -0.12% | 0.25x |
| 6 | WLFI/USD | 64.758 | 0.0069 | +0.00% | 0.72x |
| 7 | ALGO/USD | 63.935 | 0.11143 | -0.19% | 0.32x |
| 8 | SOL/USD | 61.612 | 59.86 | -0.22% | 0.94x |
| 9 | CC/USD | 61.540 | 0.08241 | +0.62% | 1.02x |
| 10 | ETH/USD | 60.600 | 1537.03 | -0.19% | 0.51x |
| 11 | XLM/USD | 60.587 | 0.117594 | -0.15% | 1.57x |
| 12 | HYPE/USD | 55.797 | 68.35 | +0.07% | 0.79x |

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

- Persisted scans: 5303; predictions: 51378; observations: 3202521.
- Matured sampled outcomes across 1/6/24/48h: 152162; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1124 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51649386415 · **Generation:** 5303 · **Legacy run:** 51649386415
**Main quote time:** 2026-12-24T19:09:58.655146+00:00 · **Legacy report time:** 2026-12-24T19:10:19.153559+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 753.38 | 83.88 | -1.10% | 0.72x | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 2 | PUMP/USD | 0.002987 | 82.11 | -0.07% | 0.57x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 3 | XRP/USD | 0.79994 | 76.89 | -0.10% | 1.00x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 48371 | 69.32 | -0.26% | 0.53x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | XLM/USD | 0.117594 | 65.52 | -0.15% | 1.57x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | CC/USD | 0.08241 | 64.86 | +0.62% | 1.02x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 7 | WLFI/USD | 0.0069 | 62.00 | +0.00% | 0.72x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 8 | SOL/USD | 59.86 | 59.90 | -0.22% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | VVV/USD | 33.076 | 57.68 | -0.12% | 0.25x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ALGO/USD | 0.11143 | 56.24 | -0.19% | 0.32x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1537.03 | 54.73 | -0.19% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 68.35 | 54.08 | +0.07% | 0.79x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD | 0.002853 | 80.65 | +0.84% | 54.65x | 1820 | STRONG 95/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

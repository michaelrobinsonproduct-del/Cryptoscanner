# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:07:02.394808+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48160042485
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc7c86aa162c1c52597dac41eddae5f29fbeea26 (atomic ledger/results publication)
**Ledger generation:** 3453 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.42 | 108.954 | 94.722 | +8.10% | +0.03% | 2.41x | 10.6 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.764e-06 | 80.840 | 79.490 | +4.85% | +0.75% | 0.76x | 2.7 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 59.92 | 69.745 | 63.877 | +1.39% | -0.05% | 1.61x | 1.7 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.58 | 66.591 | 75.128 | +3.12% | -0.03% | 0.16x | 3.4 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79002 | 64.380 | 57.801 | +0.41% | -0.20% | 1.76x | 0.1 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 758.1 | 63.604 | 71.161 | +2.50% | -0.21% | 0.35x | 2.6 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 35.23 | 57.710 | 57.577 | +0.57% | -0.23% | 1.13x | 2.8 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0489804 | 54.254 | 61.167 | +0.91% | +0.03% | 0.29x | 0.4 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.268494 | 51.996 | 42.726 | +0.99% | -0.00% | 1.93x | 1.6 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.708 | 45.171 | 54.666 | +2.53% | -0.24% | 0.17x | 3.5 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5298 | 35.910 | 33.706 | +0.49% | -0.02% | 1.23x | 5.7 | 2026-12-08T21:06:53.898350+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.722 | 341.42 | +0.03% | 2.41x |
| 2 | PEPE/USD | 79.490 | 3.764e-06 | +0.75% | 0.76x |
| 3 | HYPE/USD | 75.128 | 59.58 | -0.03% | 0.16x |
| 4 | ZEC/USD | 71.161 | 758.1 | -0.21% | 0.35x |
| 5 | SOL/USD | 63.877 | 59.92 | -0.05% | 1.61x |
| 6 | XDG/USD | 61.167 | 0.0489804 | +0.03% | 0.29x |
| 7 | XRP/USD | 57.801 | 0.79002 | -0.20% | 1.76x |
| 8 | LTC/USD | 57.577 | 35.23 | -0.23% | 1.13x |
| 9 | AVAX/USD | 54.666 | 5.708 | -0.24% | 0.17x |
| 10 | TRX/USD | 42.726 | 0.268494 | -0.00% | 1.93x |
| 11 | DOT/USD | 33.706 | 0.5298 | -0.02% | 1.23x |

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

- Persisted scans: 3453; predictions: 32353; observations: 2093777.
- Matured sampled outcomes across 1/6/24/48h: 91903; gap abstentions: 34914. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48160042485 · **Generation:** 3453 · **Legacy run:** 48160042485
**Main quote time:** 2026-12-08T21:07:02.394808+00:00 · **Legacy report time:** 2026-12-08T21:07:40.242833+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 341.42 | 108.95 | +0.03% | 2.41x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.764e-06 | 80.84 | +0.75% | 0.76x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD | 59.92 | 69.75 | -0.05% | 1.61x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 59.58 | 66.59 | -0.03% | 0.16x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | XRP/USD | 0.79002 | 64.38 | -0.20% | 1.76x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 758.1 | 63.60 | -0.21% | 0.35x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 35.23 | 57.71 | -0.23% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0489804 | 54.25 | +0.03% | 0.29x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.268494 | 52.00 | -0.00% | 1.93x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 10 | AVAX/USD | 5.708 | 45.17 | -0.24% | 0.17x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD | 0.5298 | 35.91 | -0.02% | 1.23x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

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

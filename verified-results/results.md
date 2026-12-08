# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:58:41.890795+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48181323601
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7c4786f783a8bb52fb265fb727f7fc89a808e955 (atomic ledger/results publication)
**Ledger generation:** 3464 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 346.4 | 105.354 | 97.543 | +9.68% | -0.07% | 1.82x | 4.9 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 768.37 | 86.760 | 82.135 | +3.89% | +0.04% | 1.44x | 0.1 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.3032 | 76.453 | 73.585 | +10.05% | +0.77% | 0.90x | 9.9 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SOL/USD | 59.96 | 71.972 | 64.352 | +1.46% | +0.13% | 1.70x | 1.7 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 59.72 | 70.456 | 76.829 | +3.36% | +0.07% | 0.33x | 3.3 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AAVE/USD | 89.29 | 65.515 | 74.854 | +5.20% | -0.09% | 0.11x | 3.4 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 35.16 | 61.395 | 56.175 | +0.37% | -0.11% | 1.58x | 2.8 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0487308 | 61.390 | 57.392 | +0.39% | +0.05% | 1.38x | 0.7 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.721e-06 | 60.791 | 69.708 | +3.65% | +0.05% | 0.08x | 5.4 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.269142 | 60.196 | 45.226 | +1.23% | -0.01% | 9.10x | 0.0 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79215 | 56.263 | 59.444 | +0.68% | -0.08% | 0.72x | 0.6 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XBT/USD | 47521.1 | 53.220 | 56.778 | +0.26% | -0.00% | 0.65x | 0.0 | 2026-12-08T22:58:33.192909+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.543 | 346.4 | -0.07% | 1.82x |
| 2 | ZEC/USD | 82.135 | 768.37 | +0.04% | 1.44x |
| 3 | HYPE/USD | 76.829 | 59.72 | +0.07% | 0.33x |
| 4 | AAVE/USD | 74.854 | 89.29 | -0.09% | 0.11x |
| 5 | ANTS/USD | 73.585 | 0.3032 | +0.77% | 0.90x |
| 6 | PEPE/USD | 69.708 | 3.721e-06 | +0.05% | 0.08x |
| 7 | SOL/USD | 64.352 | 59.96 | +0.13% | 1.70x |
| 8 | XRP/USD | 59.444 | 0.79215 | -0.08% | 0.72x |
| 9 | XDG/USD | 57.392 | 0.0487308 | +0.05% | 1.38x |
| 10 | XBT/USD | 56.778 | 47521.1 | -0.00% | 0.65x |
| 11 | LTC/USD | 56.175 | 35.16 | -0.11% | 1.58x |
| 12 | TRX/USD | 45.226 | 0.269142 | -0.01% | 9.10x |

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

- Persisted scans: 3464; predictions: 32483; observations: 2100289.
- Matured sampled outcomes across 1/6/24/48h: 92032; gap abstentions: 35058. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48181323601 · **Generation:** 3464 · **Legacy run:** 48181323601
**Main quote time:** 2026-12-08T22:58:41.890795+00:00 · **Legacy report time:** 2026-12-08T22:59:14.228479+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 346.4 | 105.35 | -0.07% | 1.82x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 768.37 | 86.76 | +0.04% | 1.44x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | ANTS/USD | 0.3032 | 76.45 | +0.77% | 0.90x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 4 | SOL/USD ⭐ | 59.96 | 71.97 | +0.13% | 1.70x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 59.72 | 70.46 | +0.07% | 0.33x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 6 | AAVE/USD | 89.29 | 65.52 | -0.09% | 0.11x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 35.16 | 61.39 | -0.11% | 1.58x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0487308 | 61.39 | +0.05% | 1.38x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | PEPE/USD | 3.721e-06 | 60.79 | +0.05% | 0.08x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.269142 | 60.20 | -0.01% | 9.10x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 11 | XRP/USD | 0.79215 | 56.26 | -0.08% | 0.72x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XBT/USD | 47521.1 | 53.22 | -0.00% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02552 | 78.14 | +0.16% | 2.54x | 4270 | STRONG 79/100 | HIGH 66/100 | Watch |
| 2 | BILL/USD | 0.004282 | 76.01 | +1.47% | 1.19x | 2605 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 3 | SOL/USD ⭐ | 59.97 | 69.51 | +0.13% | 1.70x | 40546 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

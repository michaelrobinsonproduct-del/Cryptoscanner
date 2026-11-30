# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T19:19:56.069099+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46493053619
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 14ff51f84b8d61862b501add9b1d0365b4573af9 (atomic ledger/results publication)
**Ledger generation:** 2483 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.04338 | 75.492 | 67.766 | +10.13% | -0.14% | 1.84x | 16.2 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ZEC/USD | 771.05 | 70.838 | 70.999 | +2.75% | +0.31% | 0.83x | 6.5 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | RE/USD | 0.22127 | 70.626 | 70.865 | +11.50% | -0.43% | 1.19x | 16.7 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.005712 | 59.126 | 65.252 | +5.54% | -0.78% | 0.78x | 10.5 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7409 | 51.734 | 58.502 | +4.50% | -0.03% | 0.34x | 17.6 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0577072 | 51.415 | 54.781 | +0.47% | +0.10% | 0.62x | 3.8 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | 2Z/USD | 0.017 | 50.755 | 61.963 | +8.42% | -1.05% | 0.40x | 29.5 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 20/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.092128 | 38.635 | 37.018 | +0.95% | -0.82% | 1.57x | 4.0 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SHIB/USD | 3.625e-06 | 33.629 | 36.606 | +1.00% | -0.17% | 0.78x | 5.5 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 92.6 | 33.149 | 40.532 | +1.08% | -0.13% | 0.33x | 5.4 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6377 | 29.997 | 36.141 | +1.11% | -0.09% | 0.43x | 9.4 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | WIF/USD | 0.1374 | 25.989 | 28.230 | +0.66% | +0.29% | 0.63x | 14.6 | 2026-11-30T19:19:46.847423+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 70.999 | 771.05 | +0.31% | 0.83x |
| 2 | RE/USD | 70.865 | 0.22127 | -0.43% | 1.19x |
| 3 | BASED/USD | 67.766 | 0.04338 | -0.14% | 1.84x |
| 4 | SPACE/USD | 65.252 | 0.005712 | -0.78% | 0.78x |
| 5 | 2Z/USD | 61.963 | 0.017 | -1.05% | 0.40x |
| 6 | TRUMP/USD | 58.502 | 0.7409 | -0.03% | 0.34x |
| 7 | XDG/USD | 54.781 | 0.0577072 | +0.10% | 0.62x |
| 8 | AAVE/USD | 40.532 | 92.6 | -0.13% | 0.33x |
| 9 | CAP/USD | 37.018 | 0.092128 | -0.82% | 1.57x |
| 10 | SHIB/USD | 36.606 | 3.625e-06 | -0.17% | 0.78x |
| 11 | DOT/USD | 36.141 | 0.6377 | -0.09% | 0.43x |
| 12 | WIF/USD | 28.230 | 0.1374 | +0.29% | 0.63x |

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

- Persisted scans: 2483; predictions: 22134; observations: 1504578.
- Matured sampled outcomes across 1/6/24/48h: 57525; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46493053619 · **Generation:** 2483 · **Legacy run:** 46493053619
**Main quote time:** 2026-11-30T19:19:56.069099+00:00 · **Legacy report time:** 2026-11-30T19:20:54.375467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.04338 | 75.49 | -0.14% | 1.84x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 2 | ZEC/USD | 771.05 | 70.84 | +0.31% | 0.83x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | RE/USD | 0.22127 | 70.63 | -0.43% | 1.19x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 4 | SPACE/USD | 0.005712 | 59.13 | -0.78% | 0.78x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | TRUMP/USD | 0.7409 | 51.73 | -0.03% | 0.34x | WEAK 26/100 | EXTREME 87/100 | Do nothing |
| 6 | XDG/USD | 0.0577072 | 51.42 | +0.10% | 0.62x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | 2Z/USD | 0.017 | 50.76 | -1.05% | 0.40x | WEAK 20/100 | EXTREME 97/100 | Do nothing |
| 8 | CAP/USD | 0.092128 | 38.63 | -0.82% | 1.57x | WEAK 39/100 | HIGH 66/100 | Watch |
| 9 | SHIB/USD | 3.625e-06 | 33.63 | -0.17% | 0.78x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | AAVE/USD | 92.6 | 33.15 | -0.13% | 0.33x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DOT/USD | 0.6377 | 30.00 | -0.09% | 0.43x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | WIF/USD | 0.1374 | 25.99 | +0.29% | 0.63x | WEAK 38/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.0433 | 57.23 | +0.21% | 1.43x | 763 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

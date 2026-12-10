# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T05:38:58.540314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48480587883
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e884b46a8df1b4ebcc552ca3f1ede3bbc3ecf05c (atomic ledger/results publication)
**Ledger generation:** 3637 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0883 | 64.453 | 46.036 | +1.61% | +0.68% | 3.00x | 22.7 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 25.324 | 62.965 | 62.510 | +1.89% | +0.05% | 1.02x | 3.2 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5437 | 58.710 | 49.875 | +0.97% | -0.02% | 1.89x | 3.7 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 358.37 | 57.042 | 50.225 | +0.32% | -0.13% | 1.74x | 14.0 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TAO/USD | 152.0256 | 53.632 | 61.346 | +1.27% | -0.08% | 0.27x | 5.0 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SUSHI/USD | 0.1308 | 49.775 | 48.563 | +4.14% | -0.23% | 1.24x | 22.9 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 25/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | ZAMA/USD | 0.0419 | 43.938 | 47.508 | +3.08% | -0.10% | 0.69x | 9.6 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | TRUST/USD | 0.07941 | 43.500 | 54.743 | +3.26% | -2.12% | 0.94x | 21.4 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.7718 | 32.839 | 34.475 | +0.69% | +0.30% | 0.69x | 9.1 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ATOM/USD | 1.0173 | 22.139 | 29.623 | +0.34% | -0.28% | 0.39x | 8.9 | 2026-12-10T05:38:52.043775+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 62.510 | 25.324 | +0.05% | 1.02x |
| 2 | TAO/USD | 61.346 | 152.0256 | -0.08% | 0.27x |
| 3 | TRUST/USD | 54.743 | 0.07941 | -2.12% | 0.94x |
| 4 | XMR/USD | 50.225 | 358.37 | -0.13% | 1.74x |
| 5 | DOT/USD | 49.875 | 0.5437 | -0.02% | 1.89x |
| 6 | SUSHI/USD | 48.563 | 0.1308 | -0.23% | 1.24x |
| 7 | ZAMA/USD | 47.508 | 0.0419 | -0.10% | 0.69x |
| 8 | FET/USD | 46.036 | 0.0883 | +0.68% | 3.00x |
| 9 | TRUMP/USD | 34.475 | 0.7718 | +0.30% | 0.69x |
| 10 | ATOM/USD | 29.623 | 1.0173 | -0.28% | 0.39x |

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

- Persisted scans: 3637; predictions: 34205; observations: 2203492.
- Matured sampled outcomes across 1/6/24/48h: 96321; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48480587883 · **Generation:** 3637 · **Legacy run:** 48480587883
**Main quote time:** 2026-12-10T05:38:58.540314+00:00 · **Legacy report time:** 2026-12-10T05:39:35.882331+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0883 | 64.45 | +0.68% | 3.00x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.324 | 62.97 | +0.05% | 1.02x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | DOT/USD | 0.5437 | 58.71 | -0.02% | 1.89x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 358.37 | 57.04 | -0.13% | 1.74x | WEAK 44/100 | HIGH 67/100 | Watch |
| 5 | TAO/USD | 152.0256 | 53.63 | -0.08% | 0.27x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SUSHI/USD | 0.1308 | 49.77 | -0.23% | 1.24x | WEAK 25/100 | EXTREME 92/100 | Do nothing |
| 7 | ZAMA/USD | 0.0419 | 43.94 | -0.10% | 0.69x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 8 | TRUST/USD | 0.07941 | 43.50 | -2.12% | 0.94x | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | TRUMP/USD | 0.7718 | 32.84 | +0.30% | 0.69x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 10 | ATOM/USD | 1.0173 | 22.14 | -0.28% | 0.39x | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0885 | 63.81 | +0.68% | 3.00x | 8081 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 25.285 | 55.55 | +0.05% | 1.02x | 10855 | MODERATE 58/100 | HIGH 68/100 | Watch |

**Same-run overlap:** FET/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

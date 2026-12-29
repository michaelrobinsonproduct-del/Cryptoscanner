# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:35:03.317919+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52637097978
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 83fbf6ade09714b6fdde963afd252e0b9c9102a9 (atomic ledger/results publication)
**Ledger generation:** 5866 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11306 | 103.108 | 93.815 | +6.05% | -0.05% | 1.96x | 7.1 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05833 | 80.911 | 86.460 | +7.03% | -0.17% | 0.53x | 8.6 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZEC/USD | 862.58 | 80.611 | 92.112 | +5.58% | -0.57% | 0.13x | 3.8 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.289 | 73.744 | 79.961 | +3.75% | -0.16% | 0.46x | 2.6 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003267 | 73.731 | 59.495 | +3.03% | -0.15% | 4.63x | 6.1 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4028 | 64.510 | 57.490 | +3.30% | +0.27% | 1.57x | 5.7 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.08885 | 55.530 | 48.638 | +0.40% | -0.11% | 1.75x | 4.5 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XMR/USD | 395.67 | 54.068 | 45.444 | +0.63% | +0.01% | 1.86x | 6.1 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRX/USD | 0.285885 | 53.041 | 40.403 | +0.56% | -0.06% | 2.29x | 1.7 | 2026-12-29T23:34:54.711176+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.815 | 0.11306 | -0.05% | 1.96x |
| 2 | ZEC/USD | 92.112 | 862.58 | -0.57% | 0.13x |
| 3 | STRK/USD | 86.460 | 0.05833 | -0.17% | 0.53x |
| 4 | NEAR/USD | 79.961 | 2.289 | -0.16% | 0.46x |
| 5 | PENGU/USD | 59.495 | 0.003267 | -0.15% | 4.63x |
| 6 | PEARL/USD | 57.490 | 1.4028 | +0.27% | 1.57x |
| 7 | CC/USD | 48.638 | 0.08885 | -0.11% | 1.75x |
| 8 | XMR/USD | 45.444 | 395.67 | +0.01% | 1.86x |
| 9 | TRX/USD | 40.403 | 0.285885 | -0.06% | 2.29x |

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

- Persisted scans: 5866; predictions: 56434; observations: 3542525.
- Matured sampled outcomes across 1/6/24/48h: 171951; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52637097978 · **Generation:** 5866 · **Legacy run:** 52637097978
**Main quote time:** 2026-12-29T23:35:03.317919+00:00 · **Legacy report time:** 2026-12-29T23:35:46.540619+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11306 | 103.11 | -0.05% | 1.96x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.05833 | 80.91 | -0.17% | 0.53x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZEC/USD | 862.58 | 80.61 | -0.57% | 0.13x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD | 2.289 | 73.74 | -0.16% | 0.46x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003267 | 73.73 | -0.15% | 4.63x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.4028 | 64.51 | +0.27% | 1.57x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD | 0.08885 | 55.53 | -0.11% | 1.75x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 8 | XMR/USD | 395.67 | 54.07 | +0.01% | 1.86x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 9 | TRX/USD | 0.285885 | 53.04 | -0.06% | 2.29x | MODERATE 57/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4009 | 70.92 | +0.27% | 1.57x | 13209 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

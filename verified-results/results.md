# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T21:16:55.351789+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49164187473
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 96185af60a821ad13a4b06407ca0ffd6e9b52dac (atomic ledger/results publication)
**Ledger generation:** 4041 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.79166 | 82.929 | 67.221 | +1.86% | +0.14% | 3.19x | 1.6 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.77 | 81.123 | 83.470 | +4.18% | -0.36% | 0.94x | 1.6 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1477.42 | 75.918 | 64.528 | +1.37% | +0.06% | 2.11x | 0.1 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0041 | 72.546 | 81.083 | +5.75% | +0.17% | 0.06x | 6.3 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5188 | 70.684 | 66.516 | +1.84% | +0.02% | 1.41x | 2.8 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 57.92 | 64.587 | 64.314 | +1.45% | -0.03% | 1.04x | 1.7 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 40.16 | 63.149 | 58.855 | +0.80% | -0.22% | 1.54x | 2.5 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | KAS/USD | 0.02418 | 60.346 | 70.629 | +8.53% | -0.53% | 0.24x | 20.7 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 729.2 | 60.171 | 69.295 | +2.13% | -0.31% | 0.24x | 1.2 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 47919.7 | 59.619 | 59.651 | +0.67% | +0.04% | 0.97x | 0.0 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5579 | 50.684 | 56.776 | +3.68% | +0.20% | 0.29x | 1.8 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0481099 | 45.423 | 46.813 | +1.16% | +0.00% | 0.86x | 0.0 | 2026-12-13T21:16:49.108214+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 83.470 | 61.77 | -0.36% | 0.94x |
| 2 | UNI/USD | 81.083 | 4.0041 | +0.17% | 0.06x |
| 3 | KAS/USD | 70.629 | 0.02418 | -0.53% | 0.24x |
| 4 | ZEC/USD | 69.295 | 729.2 | -0.31% | 0.24x |
| 5 | XRP/USD | 67.221 | 0.79166 | +0.14% | 3.19x |
| 6 | NEAR/USD | 66.516 | 2.5188 | +0.02% | 1.41x |
| 7 | ETH/USD | 64.528 | 1477.42 | +0.06% | 2.11x |
| 8 | SOL/USD | 64.314 | 57.92 | -0.03% | 1.04x |
| 9 | XBT/USD | 59.651 | 47919.7 | +0.04% | 0.97x |
| 10 | LTC/USD | 58.855 | 40.16 | -0.22% | 1.54x |
| 11 | DOT/USD | 56.776 | 0.5579 | +0.20% | 0.29x |
| 12 | XDG/USD | 46.813 | 0.0481099 | +0.00% | 0.86x |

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

- Persisted scans: 4041; predictions: 38720; observations: 2445038.
- Matured sampled outcomes across 1/6/24/48h: 114091; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49164187473 · **Generation:** 4041 · **Legacy run:** 49164187473
**Main quote time:** 2026-12-13T21:16:55.351789+00:00 · **Legacy report time:** 2026-12-13T21:17:43.158393+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79166 | 82.93 | +0.14% | 3.19x | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 61.77 | 81.12 | -0.36% | 0.94x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD ⭐ | 1477.42 | 75.92 | +0.06% | 2.11x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 4.0041 | 72.55 | +0.17% | 0.06x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.5188 | 70.68 | +0.02% | 1.41x | STRONG 70/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 57.92 | 64.59 | -0.03% | 1.04x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 40.16 | 63.15 | -0.22% | 1.54x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | KAS/USD | 0.02418 | 60.35 | -0.53% | 0.24x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 9 | ZEC/USD | 729.2 | 60.17 | -0.31% | 0.24x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 47919.7 | 59.62 | +0.04% | 0.97x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 11 | DOT/USD | 0.5579 | 50.68 | +0.20% | 0.29x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 12 | XDG/USD | 0.0481099 | 45.42 | +0.00% | 0.86x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 353.79 | 88.33 | +1.37% | 4.12x | 9204 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79153 | 80.06 | +0.14% | 3.19x | 14503 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1477.83 | 73.21 | +0.06% | 2.11x | 29359 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

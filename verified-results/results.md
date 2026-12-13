# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T06:42:06.290457+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49077338125
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60e69a8fcda8063a2b965a0c856522c6632209f9 (atomic ledger/results publication)
**Ledger generation:** 3979 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.016 | 93.620 | 81.751 | +6.06% | -0.63% | 3.71x | 6.2 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | KAS/USD | 0.02404 | 91.069 | 69.748 | +7.90% | +1.26% | 3.32x | 25.0 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002491 | 90.269 | 71.837 | +5.82% | +0.69% | 2.91x | 8.0 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 61.7 | 77.094 | 82.644 | +4.06% | +0.00% | 0.45x | 1.6 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.5318 | 72.770 | 65.532 | +6.18% | -0.33% | 1.89x | 24.0 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | ETH/USD | 1489.36 | 68.843 | 70.263 | +2.19% | -0.00% | 0.86x | 0.1 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 48480 | 66.791 | 67.890 | +1.84% | -0.03% | 0.91x | 0.0 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 57.99 | 65.400 | 65.173 | +1.58% | -0.05% | 1.05x | 1.7 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LINK/USD | 7.26279 | 63.883 | 58.376 | +1.91% | +0.01% | 1.55x | 1.9 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | VVV/USD | 23.474 | 63.721 | 73.433 | +5.42% | -1.54% | 0.80x | 4.7 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.7911 | 61.269 | 67.032 | +1.79% | +0.08% | 0.38x | 1.0 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.5198 | 58.886 | 65.012 | +1.88% | -0.11% | 0.44x | 6.4 | 2026-12-13T06:41:58.180735+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.644 | 61.7 | +0.00% | 0.45x |
| 2 | UNI/USD | 81.751 | 4.016 | -0.63% | 3.71x |
| 3 | VVV/USD | 73.433 | 23.474 | -1.54% | 0.80x |
| 4 | PUMP/USD | 71.837 | 0.002491 | +0.69% | 2.91x |
| 5 | ETH/USD | 70.263 | 1489.36 | -0.00% | 0.86x |
| 6 | KAS/USD | 69.748 | 0.02404 | +1.26% | 3.32x |
| 7 | XBT/USD | 67.890 | 48480 | -0.03% | 0.91x |
| 8 | XRP/USD | 67.032 | 0.7911 | +0.08% | 0.38x |
| 9 | PIEVERSE/USD | 65.532 | 4.5318 | -0.33% | 1.89x |
| 10 | SOL/USD | 65.173 | 57.99 | -0.05% | 1.05x |
| 11 | NEAR/USD | 65.012 | 2.5198 | -0.11% | 0.44x |
| 12 | LINK/USD | 58.376 | 7.26279 | +0.01% | 1.55x |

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

- Persisted scans: 3979; predictions: 37976; observations: 2407714.
- Matured sampled outcomes across 1/6/24/48h: 111055; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 908 (sampled only; not a success-rate estimate).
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

**Writer:** 49077338125 · **Generation:** 3979 · **Legacy run:** 49077338125
**Main quote time:** 2026-12-13T06:42:06.290457+00:00 · **Legacy report time:** 2026-12-13T06:43:01.101365+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.016 | 93.62 | -0.63% | 3.71x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02404 | 91.07 | +1.26% | 3.32x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.002491 | 90.27 | +0.69% | 2.91x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD | 61.7 | 77.09 | +0.00% | 0.45x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | PIEVERSE/USD | 4.5318 | 72.77 | -0.33% | 1.89x | MODERATE 46/100 | VERY_HIGH 78/100 | Watch |
| 6 | ETH/USD | 1489.36 | 68.84 | -0.00% | 0.86x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 48480 | 66.79 | -0.03% | 0.91x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 57.99 | 65.40 | -0.05% | 1.05x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | LINK/USD | 7.26279 | 63.88 | +0.01% | 1.55x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | VVV/USD | 23.474 | 63.72 | -1.54% | 0.80x | WEAK 37/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | XRP/USD | 0.7911 | 61.27 | +0.08% | 0.38x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.5198 | 58.89 | -0.11% | 0.44x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.2944 | 87.32 | +7.80% | 24.00x | 4514 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02403 | 86.14 | +1.26% | 3.32x | 3755 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.00249 | 82.41 | +0.69% | 2.91x | 1761 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | TNSR/USD | 0.01691 | 82.01 | +1.62% | 2.56x | 6670 | STRONG 86/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** KAS/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T10:32:07.759563+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52947594779
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** be94c1047f0b1c0d9f09f85c297ec9aee95fa8ee (atomic ledger/results publication)
**Ledger generation:** 6042 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08131 | 119.269 | 91.978 | +10.49% | +2.46% | 2.90x | 16.0 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.94 | 98.047 | 94.167 | +5.70% | -0.09% | 1.43x | 1.4 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 1051.75 | 90.503 | 97.287 | +8.05% | -0.22% | 0.43x | 5.4 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CC/USD | 0.10302 | 88.974 | 93.495 | +5.85% | -1.11% | 1.10x | 4.9 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ETH/USD | 1631.46 | 84.963 | 71.168 | +2.31% | -0.24% | 3.84x | 0.1 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DASH/USD | 35.979 | 84.696 | 83.904 | +5.16% | +0.04% | 1.06x | 12.0 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003595 | 84.668 | 68.970 | +3.25% | +0.14% | 6.00x | 8.4 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6437 | 80.599 | 78.330 | +3.71% | -0.03% | 1.24x | 5.3 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 41.21 | 68.741 | 70.874 | +2.61% | -0.10% | 0.84x | 4.9 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 50771.3 | 68.737 | 66.535 | +1.65% | -0.33% | 1.38x | 0.0 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ATOM/USD | 0.9935 | 65.111 | 72.849 | +8.48% | -0.07% | 0.26x | 9.1 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | BNB/USD | 472.46 | 62.964 | 48.566 | +1.88% | -0.12% | 3.62x | 1.7 | 2026-12-31T10:32:00.066126+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.287 | 1051.75 | -0.22% | 0.43x |
| 2 | HYPE/USD | 94.167 | 69.94 | -0.09% | 1.43x |
| 3 | CC/USD | 93.495 | 0.10302 | -1.11% | 1.10x |
| 4 | STRK/USD | 91.978 | 0.08131 | +2.46% | 2.90x |
| 5 | DASH/USD | 83.904 | 35.979 | +0.04% | 1.06x |
| 6 | NEAR/USD | 78.330 | 2.6437 | -0.03% | 1.24x |
| 7 | ATOM/USD | 72.849 | 0.9935 | -0.07% | 0.26x |
| 8 | ETH/USD | 71.168 | 1631.46 | -0.24% | 3.84x |
| 9 | LTC/USD | 70.874 | 41.21 | -0.10% | 0.84x |
| 10 | PUMP/USD | 68.970 | 0.003595 | +0.14% | 6.00x |
| 11 | XBT/USD | 66.535 | 50771.3 | -0.33% | 1.38x |
| 12 | BNB/USD | 48.566 | 472.46 | -0.12% | 3.62x |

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

- Persisted scans: 6042; predictions: 58524; observations: 3648952.
- Matured sampled outcomes across 1/6/24/48h: 179836; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1241 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52947594779 · **Generation:** 6042 · **Legacy run:** 52947594779
**Main quote time:** 2026-12-31T10:32:07.759563+00:00 · **Legacy report time:** 2026-12-31T10:32:45.429961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08131 | 119.27 | +2.46% | 2.90x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 69.94 | 98.05 | -0.09% | 1.43x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 1051.75 | 90.50 | -0.22% | 0.43x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | CC/USD | 0.10302 | 88.97 | -1.11% | 1.10x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 5 | ETH/USD | 1631.46 | 84.96 | -0.24% | 3.84x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | DASH/USD | 35.979 | 84.70 | +0.04% | 1.06x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.003595 | 84.67 | +0.14% | 6.00x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.6437 | 80.60 | -0.03% | 1.24x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 41.21 | 68.74 | -0.10% | 0.84x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 50771.3 | 68.74 | -0.33% | 1.38x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | ATOM/USD | 0.9935 | 65.11 | -0.07% | 0.26x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 12 | BNB/USD | 472.46 | 62.96 | -0.12% | 3.62x | MODERATE 61/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08099 | 99.99 | +2.46% | 2.90x | 21550 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003596 | 81.97 | +0.14% | 6.00x | 6960 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T04:15:05.215538+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47477118092
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3c3e2d2125aa32805efd759a302911084be5394b (atomic ledger/results publication)
**Ledger generation:** 3081 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STABLE/USD | 0.02115 | 87.061 | 70.278 | +7.74% | +2.37% | 1.50x | 14.2 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | UNI/USD | 3.7982 | 76.697 | 67.986 | +2.14% | +1.03% | 1.36x | 4.0 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0868 | 73.949 | 64.056 | +2.12% | +1.05% | 1.46x | 11.5 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.0446 | 68.466 | 61.980 | +1.32% | +1.26% | 1.02x | 4.5 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.07238 | 68.237 | 63.059 | +5.76% | +1.69% | 0.67x | 34.7 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002283 | 66.866 | 69.685 | +3.68% | +0.71% | 0.36x | 13.2 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 144.7104 | 62.257 | 57.554 | +1.00% | +1.54% | 0.70x | 8.8 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 34.27 | 62.231 | 63.727 | +1.87% | +0.97% | 0.36x | 8.8 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04162 | 61.633 | 57.859 | +4.05% | +1.27% | 0.74x | 9.6 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XLM/USD | 0.104851 | 61.396 | 59.382 | +1.07% | +0.76% | 0.82x | 6.2 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BNB/USD | 432.01 | 61.395 | 56.894 | +0.54% | +0.69% | 1.11x | 3.7 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CC/USD | 0.06594 | 59.888 | 53.598 | +2.15% | +1.62% | 0.82x | 4.6 | 2026-12-05T04:14:58.909042+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STABLE/USD | 70.278 | 0.02115 | +2.37% | 1.50x |
| 2 | PUMP/USD | 69.685 | 0.002283 | +0.71% | 0.36x |
| 3 | UNI/USD | 67.986 | 3.7982 | +1.03% | 1.36x |
| 4 | ENA/USD | 64.056 | 0.0868 | +1.05% | 1.46x |
| 5 | LTC/USD | 63.727 | 34.27 | +0.97% | 0.36x |
| 6 | USELESS/USD | 63.059 | 0.07238 | +1.69% | 0.67x |
| 7 | HBAR/USD | 61.980 | 0.0446 | +1.26% | 1.02x |
| 8 | XLM/USD | 59.382 | 0.104851 | +0.76% | 0.82x |
| 9 | SKY/USD | 57.859 | 0.04162 | +1.27% | 0.74x |
| 10 | TAO/USD | 57.554 | 144.7104 | +1.54% | 0.70x |
| 11 | BNB/USD | 56.894 | 432.01 | +0.69% | 1.11x |
| 12 | CC/USD | 53.598 | 0.06594 | +1.62% | 0.82x |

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

- Persisted scans: 3081; predictions: 27971; observations: 1868541.
- Matured sampled outcomes across 1/6/24/48h: 77380; gap abstentions: 30917. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47477118092 · **Generation:** 3081 · **Legacy run:** 47477118092
**Main quote time:** 2026-12-05T04:15:05.215538+00:00 · **Legacy report time:** 2026-12-05T04:15:29.443485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD | 0.02115 | 87.06 | +2.37% | 1.50x | STRONG 84/100 | HIGH 66/100 | Watch |
| 2 | UNI/USD | 3.7982 | 76.70 | +1.03% | 1.36x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.0868 | 73.95 | +1.05% | 1.46x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | HBAR/USD | 0.0446 | 68.47 | +1.26% | 1.02x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | USELESS/USD | 0.07238 | 68.24 | +1.69% | 0.67x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 6 | PUMP/USD | 0.002283 | 66.87 | +0.71% | 0.36x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 144.7104 | 62.26 | +1.54% | 0.70x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 34.27 | 62.23 | +0.97% | 0.36x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | SKY/USD | 0.04162 | 61.63 | +1.27% | 0.74x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 10 | XLM/USD | 0.104851 | 61.40 | +0.76% | 0.82x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | BNB/USD | 432.01 | 61.40 | +0.69% | 1.11x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 12 | CC/USD | 0.06594 | 59.89 | +1.62% | 0.82x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00792 | 80.16 | +0.76% | 4.89x | 8369 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | SENT/USD | 0.021723 | 80.03 | +3.74% | 3.92x | 5198 | STRONG 90/100 | VERY_HIGH 83/100 | Watch |
| 3 | BILL/USD | 0.003383 | 79.28 | +1.99% | 1.42x | 3772 | STRONG 80/100 | HIGH 66/100 | Watch |
| 4 | CT/USD | 0.1284 | 71.36 | +1.82% | 1.36x | 2832 | STRONG 71/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T10:01:28.777176+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52943384031
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** de0adc956fc1995b65916eaef5bd4f2eba9f991c (atomic ledger/results publication)
**Ledger generation:** 6040 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1047.13 | 106.307 | 94.371 | +7.58% | +0.12% | 2.13x | 11.3 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DASH/USD | 35.856 | 101.263 | 84.627 | +4.80% | +0.33% | 2.51x | 5.3 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.10384 | 97.250 | 95.669 | +6.69% | +0.97% | 0.67x | 8.7 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.8 | 91.029 | 91.969 | +5.49% | +0.37% | 0.72x | 2.9 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07919 | 85.069 | 94.926 | +7.61% | -0.28% | 0.15x | 10.1 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5624 | 79.003 | 62.934 | +1.26% | +0.21% | 4.95x | 1.8 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 41.39 | 76.719 | 74.024 | +3.06% | +0.27% | 1.14x | 4.8 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6381 | 76.234 | 76.598 | +3.49% | -0.08% | 1.00x | 5.7 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04361 | 74.306 | 58.003 | +1.42% | +0.32% | 2.47x | 2.3 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ATOM/USD | 1.0061 | 72.106 | 69.903 | +9.86% | -0.42% | 1.43x | 14.9 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | GBP/USD | 1.27416 | 71.718 | 56.424 | +0.33% | +0.06% | 2.66x | 1.8 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 50831.9 | 69.209 | 67.385 | +1.77% | +0.03% | 1.17x | 0.0 | 2026-12-31T10:01:20.441983+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 95.669 | 0.10384 | +0.97% | 0.67x |
| 2 | STRK/USD | 94.926 | 0.07919 | -0.28% | 0.15x |
| 3 | ZEC/USD | 94.371 | 1047.13 | +0.12% | 2.13x |
| 4 | HYPE/USD | 91.969 | 69.8 | +0.37% | 0.72x |
| 5 | DASH/USD | 84.627 | 35.856 | +0.33% | 2.51x |
| 6 | NEAR/USD | 76.598 | 2.6381 | -0.08% | 1.00x |
| 7 | LTC/USD | 74.024 | 41.39 | +0.27% | 1.14x |
| 8 | ATOM/USD | 69.903 | 1.0061 | -0.42% | 1.43x |
| 9 | XBT/USD | 67.385 | 50831.9 | +0.03% | 1.17x |
| 10 | SUI/USD | 62.934 | 0.5624 | +0.21% | 4.95x |
| 11 | NIGHT/USD | 58.003 | 0.04361 | +0.32% | 2.47x |
| 12 | GBP/USD | 56.424 | 1.27416 | +0.06% | 2.66x |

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

- Persisted scans: 6040; predictions: 58500; observations: 3647742.
- Matured sampled outcomes across 1/6/24/48h: 179692; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1238 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52943384031 · **Generation:** 6040 · **Legacy run:** 52943384031
**Main quote time:** 2026-12-31T10:01:28.777176+00:00 · **Legacy report time:** 2026-12-31T10:02:17.510389+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1047.13 | 106.31 | +0.12% | 2.13x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | DASH/USD ⭐ | 35.856 | 101.26 | +0.33% | 2.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.10384 | 97.25 | +0.97% | 0.67x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 69.8 | 91.03 | +0.37% | 0.72x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | STRK/USD | 0.07919 | 85.07 | -0.28% | 0.15x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 6 | SUI/USD | 0.5624 | 79.00 | +0.21% | 4.95x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD ⭐ | 41.39 | 76.72 | +0.27% | 1.14x | STRONG 83/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.6381 | 76.23 | -0.08% | 1.00x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.04361 | 74.31 | +0.32% | 2.47x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 10 | ATOM/USD | 1.0061 | 72.11 | -0.42% | 1.43x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 11 | GBP/USD | 1.27416 | 71.72 | +0.06% | 2.66x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 50831.9 | 69.21 | +0.03% | 1.17x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 35.856 | 91.25 | +0.33% | 2.51x | 7294 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1046.97 | 89.98 | +0.12% | 2.13x | 48353 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | QNT/USD | 117.89 | 84.73 | +0.49% | 3.39x | 3680 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 41.42 | 81.33 | +0.27% | 1.14x | 19512 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, DASH/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

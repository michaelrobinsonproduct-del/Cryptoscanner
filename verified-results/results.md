# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T06:10:30.685236+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48725450190
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5333379bdef09df7ba5be16039ad5a486f5003d5 (atomic ledger/results publication)
**Ledger generation:** 3766 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.12544 | 122.290 | 94.960 | +6.95% | +2.64% | 2.41x | 6.9 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10058 | 86.296 | 80.163 | +4.16% | +0.69% | 1.27x | 8.0 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 36.6 | 70.654 | 63.342 | +1.58% | +0.03% | 1.72x | 5.5 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5719 | 56.804 | 49.282 | +0.30% | +0.00% | 1.75x | 3.5 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CAP/USD | 0.102833 | 56.678 | 41.362 | +2.52% | +0.06% | 2.80x | 30.5 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XDG/USD | 0.047096 | 50.602 | 43.602 | +0.43% | +0.06% | 1.67x | 2.7 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124891 | 47.946 | 42.628 | +0.49% | -0.09% | 1.57x | 2.2 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.77205 | 47.102 | 43.614 | +1.92% | +0.72% | 0.99x | 28.4 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4789 | 42.916 | 33.273 | +0.88% | +0.37% | 1.78x | 11.5 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XMR/USD | 347.1 | 41.972 | 49.012 | +1.06% | -0.43% | 0.51x | 19.0 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | FET/USD | 0.0878 | 38.260 | 41.406 | +1.74% | +0.11% | 0.63x | 22.8 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.023512 | 34.462 | 36.124 | +1.30% | -0.20% | 0.93x | 7.7 | 2026-12-11T06:10:24.075696+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 94.960 | 0.12544 | +2.64% | 2.41x |
| 2 | ALGO/USD | 80.163 | 0.10058 | +0.69% | 1.27x |
| 3 | LTC/USD | 63.342 | 36.6 | +0.03% | 1.72x |
| 4 | SUI/USD | 49.282 | 0.5719 | +0.00% | 1.75x |
| 5 | XMR/USD | 49.012 | 347.1 | -0.43% | 0.51x |
| 6 | DGAI/USD | 43.614 | 0.77205 | +0.72% | 0.99x |
| 7 | XDG/USD | 43.602 | 0.047096 | +0.06% | 1.67x |
| 8 | ADA/USD | 42.628 | 0.124891 | -0.09% | 1.57x |
| 9 | FET/USD | 41.406 | 0.0878 | +0.11% | 0.63x |
| 10 | CAP/USD | 41.362 | 0.102833 | +0.06% | 2.80x |
| 11 | SENT/USD | 36.124 | 0.023512 | -0.20% | 0.93x |
| 12 | PEARL/USD | 33.273 | 1.4789 | +0.37% | 1.78x |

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

- Persisted scans: 3766; predictions: 35446; observations: 2279869.
- Matured sampled outcomes across 1/6/24/48h: 100832; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48725450190 · **Generation:** 3766 · **Legacy run:** 48725450190
**Main quote time:** 2026-12-11T06:10:30.685236+00:00 · **Legacy report time:** 2026-12-11T06:11:21.481123+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12544 | 122.29 | +2.64% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10058 | 86.30 | +0.69% | 1.27x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 36.6 | 70.65 | +0.03% | 1.72x | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5719 | 56.80 | +0.00% | 1.75x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 5 | CAP/USD ⭐ | 0.102833 | 56.68 | +0.06% | 2.80x | STRONG 73/100 | HIGH 67/100 | Watch |
| 6 | XDG/USD ⭐ | 0.047096 | 50.60 | +0.06% | 1.67x | STRONG 70/100 | HIGH 55/100 | Watch |
| 7 | ADA/USD | 0.124891 | 47.95 | -0.09% | 1.57x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.77205 | 47.10 | +0.72% | 0.99x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 9 | PEARL/USD | 1.4789 | 42.92 | +0.37% | 1.78x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 10 | XMR/USD | 347.1 | 41.97 | -0.43% | 0.51x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | FET/USD | 0.0878 | 38.26 | +0.11% | 0.63x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SENT/USD | 0.023512 | 34.46 | -0.20% | 0.93x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.125238 | 97.63 | +2.64% | 2.41x | 8670 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10056 | 88.14 | +0.69% | 1.27x | 15271 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | RIVER/USD | 0.7341 | 78.23 | +3.09% | 3.64x | 1646 | STRONG 89/100 | VERY_HIGH 83/100 | Watch |
| 4 | CAP/USD ⭐ | 0.10285 | 65.20 | +0.06% | 2.80x | 9376 | STRONG 78/100 | HIGH 67/100 | Watch |
| 5 | AKE/USD | 0.00054394 | 51.56 | +0.22% | 1.55x | 4139 | MODERATE 56/100 | EXTREME 89/100 | Do nothing |
| 6 | XDG/USD ⭐ | 0.0470467 | 48.98 | +0.06% | 1.67x | 5415 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, ALGO/USD, CAP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

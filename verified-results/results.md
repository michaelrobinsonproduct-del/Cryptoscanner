# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T06:43:24.698014+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48729387090
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a5043822ca369cf1627dc5ba90d7ac2c74ae1355 (atomic ledger/results publication)
**Ledger generation:** 3769 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.1245 | 90.060 | 96.010 | +6.14% | -0.73% | 0.77x | 1.7 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78408 | 75.165 | 58.318 | +0.48% | +0.37% | 2.56x | 0.1 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 347.08 | 70.251 | 54.065 | +1.05% | +0.32% | 2.46x | 9.2 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 36.68 | 65.575 | 66.267 | +1.80% | +0.19% | 0.84x | 2.7 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09871 | 64.638 | 65.522 | +2.23% | -0.07% | 0.95x | 10.1 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.023743 | 54.023 | 43.983 | +2.30% | +1.10% | 1.46x | 5.9 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CAP/USD | 0.103209 | 51.343 | 51.865 | +2.89% | +0.61% | 0.65x | 14.4 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5722 | 48.820 | 50.941 | +0.35% | +0.21% | 0.68x | 1.7 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0473416 | 47.840 | 48.738 | +0.95% | +0.49% | 0.66x | 0.3 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | RIVER/USD | 0.7094 | 44.636 | 56.097 | +9.83% | -2.73% | 1.22x | 39.6 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | WEAK 17/100 | EXTREME 96/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.125209 | 40.109 | 41.918 | +0.75% | +0.38% | 0.63x | 7.3 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.0689 | 39.701 | 36.648 | +0.54% | +0.42% | 1.09x | 4.4 | 2026-12-11T06:43:15.944268+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 96.010 | 0.1245 | -0.73% | 0.77x |
| 2 | LTC/USD | 66.267 | 36.68 | +0.19% | 0.84x |
| 3 | ALGO/USD | 65.522 | 0.09871 | -0.07% | 0.95x |
| 4 | XRP/USD | 58.318 | 0.78408 | +0.37% | 2.56x |
| 5 | RIVER/USD | 56.097 | 0.7094 | -2.73% | 1.22x |
| 6 | XMR/USD | 54.065 | 347.08 | +0.32% | 2.46x |
| 7 | CAP/USD | 51.865 | 0.103209 | +0.61% | 0.65x |
| 8 | SUI/USD | 50.941 | 0.5722 | +0.21% | 0.68x |
| 9 | XDG/USD | 48.738 | 0.0473416 | +0.49% | 0.66x |
| 10 | SENT/USD | 43.983 | 0.023743 | +1.10% | 1.46x |
| 11 | ADA/USD | 41.918 | 0.125209 | +0.38% | 0.63x |
| 12 | CC/USD | 36.648 | 0.0689 | +0.42% | 1.09x |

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

- Persisted scans: 3769; predictions: 35479; observations: 2281657.
- Matured sampled outcomes across 1/6/24/48h: 100936; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48729387090 · **Generation:** 3769 · **Legacy run:** 48729387090
**Main quote time:** 2026-12-11T06:43:24.698014+00:00 · **Legacy report time:** 2026-12-11T06:44:17.537095+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.1245 | 90.06 | -0.73% | 0.77x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78408 | 75.16 | +0.37% | 2.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 347.08 | 70.25 | +0.32% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 36.68 | 65.57 | +0.19% | 0.84x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 5 | ALGO/USD | 0.09871 | 64.64 | -0.07% | 0.95x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | SENT/USD ⭐ | 0.023743 | 54.02 | +1.10% | 1.46x | STRONG 82/100 | HIGH 67/100 | Watch |
| 7 | CAP/USD | 0.103209 | 51.34 | +0.61% | 0.65x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | SUI/USD | 0.5722 | 48.82 | +0.21% | 0.68x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0473416 | 47.84 | +0.49% | 0.66x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | RIVER/USD | 0.7094 | 44.64 | -2.73% | 1.22x | WEAK 17/100 | EXTREME 96/100 | Do nothing |
| 11 | ADA/USD | 0.125209 | 40.11 | +0.38% | 0.63x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.0689 | 39.70 | +0.42% | 1.09x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7837 | 64.29 | +0.37% | 2.56x | 24930 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.023743 | 56.70 | +1.10% | 1.46x | 3516 | STRONG 83/100 | HIGH 67/100 | Watch |
| 3 | XMR/USD ⭐ | 347.08 | 54.19 | +0.32% | 2.46x | 8429 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 4 | DGAI/USD | 0.77045 | 51.70 | +0.13% | 1.06x | 39591 | WEAK 36/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XRP/USD, XMR/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

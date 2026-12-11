# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T08:50:38.523944+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48747571806
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a86802c8792794cf1fb97222b6e01ab1a49cb03 (atomic ledger/results publication)
**Ledger generation:** 3777 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.024196 | 81.827 | 56.955 | +4.25% | +1.97% | 3.28x | 7.4 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | STRONG 96/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.104322 | 71.244 | 64.365 | +4.00% | +1.13% | 1.13x | 6.1 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09874 | 59.685 | 66.243 | +2.26% | -0.85% | 0.77x | 9.1 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | GBP/USD | 1.29597 | 57.362 | 57.741 | +0.43% | -0.01% | 0.97x | 0.5 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XLM/USD | 0.119527 | 56.240 | 64.779 | +1.90% | -0.77% | 0.53x | 2.3 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | LTC/USD | 36.46 | 55.739 | 61.982 | +1.19% | -0.16% | 0.46x | 2.7 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.269532 | 54.517 | 42.530 | +0.46% | +0.01% | 2.20x | 2.9 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0937 | 53.548 | 41.882 | +0.86% | +0.64% | 1.85x | 10.7 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PAXG/USD | 3690.7 | 49.294 | 45.585 | +1.15% | -0.04% | 1.39x | 1.0 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AKE/USD | 0.000556 | 48.508 | 44.117 | +4.41% | -0.51% | 1.70x | 36.8 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 29/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0470273 | 40.926 | 47.611 | +0.28% | -0.13% | 0.40x | 1.2 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | GRASS/USD | 0.3053 | 36.436 | 31.069 | +0.46% | +0.69% | 1.19x | 19.7 | 2026-12-11T08:50:31.967291+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 66.243 | 0.09874 | -0.85% | 0.77x |
| 2 | XLM/USD | 64.779 | 0.119527 | -0.77% | 0.53x |
| 3 | CAP/USD | 64.365 | 0.104322 | +1.13% | 1.13x |
| 4 | LTC/USD | 61.982 | 36.46 | -0.16% | 0.46x |
| 5 | GBP/USD | 57.741 | 1.29597 | -0.01% | 0.97x |
| 6 | SENT/USD | 56.955 | 0.024196 | +1.97% | 3.28x |
| 7 | XDG/USD | 47.611 | 0.0470273 | -0.13% | 0.40x |
| 8 | PAXG/USD | 45.585 | 3690.7 | -0.04% | 1.39x |
| 9 | AKE/USD | 44.117 | 0.000556 | -0.51% | 1.70x |
| 10 | TRX/USD | 42.530 | 0.269532 | +0.01% | 2.20x |
| 11 | ENA/USD | 41.882 | 0.0937 | +0.64% | 1.85x |
| 12 | GRASS/USD | 31.069 | 0.3053 | +0.69% | 1.19x |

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

- Persisted scans: 3777; predictions: 35575; observations: 2286433.
- Matured sampled outcomes across 1/6/24/48h: 101413; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 693 (sampled only; not a success-rate estimate).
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

**Writer:** 48747571806 · **Generation:** 3777 · **Legacy run:** 48747571806
**Main quote time:** 2026-12-11T08:50:38.523944+00:00 · **Legacy report time:** 2026-12-11T08:51:29.211850+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024196 | 81.83 | +1.97% | 3.28x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.104322 | 71.24 | +1.13% | 1.13x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.09874 | 59.68 | -0.85% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | GBP/USD | 1.29597 | 57.36 | -0.01% | 0.97x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | XLM/USD | 0.119527 | 56.24 | -0.77% | 0.53x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | LTC/USD | 36.46 | 55.74 | -0.16% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TRX/USD | 0.269532 | 54.52 | +0.01% | 2.20x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | ENA/USD | 0.0937 | 53.55 | +0.64% | 1.85x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | PAXG/USD | 3690.7 | 49.29 | -0.04% | 1.39x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | AKE/USD | 0.000556 | 48.51 | -0.51% | 1.70x | WEAK 29/100 | EXTREME 85/100 | Do nothing |
| 11 | XDG/USD | 0.0470273 | 40.93 | -0.13% | 0.40x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | GRASS/USD | 0.3053 | 36.44 | +0.69% | 1.19x | MODERATE 48/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024196 | 87.91 | +1.97% | 3.28x | 3766 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.104322 | 87.22 | +1.13% | 1.13x | 9283 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SENT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

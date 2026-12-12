# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T13:05:56.536763+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48977124023
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 647590972c00755ce7443929569673531aeee9c5 (atomic ledger/results publication)
**Ledger generation:** 3902 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 739.97 | 91.676 | 77.418 | +3.21% | -0.15% | 2.59x | 0.1 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78427 | 79.314 | 64.142 | +1.32% | +0.29% | 2.37x | 0.1 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 57.89 | 70.079 | 61.467 | +1.05% | +0.09% | 1.82x | 1.7 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1466.25 | 67.934 | 63.397 | +1.20% | +0.18% | 1.37x | 0.1 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XLM/USD | 0.124364 | 66.774 | 52.055 | +0.80% | -0.06% | 4.22x | 1.6 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FLR/USD | 0.004225 | 64.564 | 60.895 | +5.28% | +0.84% | 0.95x | 14.2 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XBT/USD | 47744.8 | 61.019 | 67.102 | +1.73% | +0.11% | 0.34x | 0.0 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.79021 | 58.932 | 60.552 | +2.89% | +0.04% | 0.82x | 7.5 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 39 | 55.308 | 58.590 | +0.88% | -0.18% | 0.76x | 5.1 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.815 | 53.257 | 56.512 | +2.38% | +0.22% | 0.56x | 1.7 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.271615 | 50.699 | 49.924 | +1.48% | +0.02% | 1.07x | 0.7 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 60.09 | 49.968 | 56.613 | +0.47% | -0.17% | 0.42x | 3.3 | 2026-12-12T13:05:49.136531+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.418 | 739.97 | -0.15% | 2.59x |
| 2 | XBT/USD | 67.102 | 47744.8 | +0.11% | 0.34x |
| 3 | XRP/USD | 64.142 | 0.78427 | +0.29% | 2.37x |
| 4 | ETH/USD | 63.397 | 1466.25 | +0.18% | 1.37x |
| 5 | SOL/USD | 61.467 | 57.89 | +0.09% | 1.82x |
| 6 | FLR/USD | 60.895 | 0.004225 | +0.84% | 0.95x |
| 7 | DGAI/USD | 60.552 | 0.79021 | +0.04% | 0.82x |
| 8 | LTC/USD | 58.590 | 39 | -0.18% | 0.76x |
| 9 | HYPE/USD | 56.613 | 60.09 | -0.17% | 0.42x |
| 10 | AVAX/USD | 56.512 | 5.815 | +0.22% | 0.56x |
| 11 | XLM/USD | 52.055 | 0.124364 | -0.06% | 4.22x |
| 12 | TRX/USD | 49.924 | 0.271615 | +0.02% | 1.07x |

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

- Persisted scans: 3902; predictions: 37061; observations: 2361387.
- Matured sampled outcomes across 1/6/24/48h: 107346; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 819 (sampled only; not a success-rate estimate).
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

**Writer:** 48977124023 · **Generation:** 3902 · **Legacy run:** 48977124023
**Main quote time:** 2026-12-12T13:05:56.536763+00:00 · **Legacy report time:** 2026-12-12T13:06:46.974691+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 739.97 | 91.68 | -0.15% | 2.59x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78427 | 79.31 | +0.29% | 2.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 57.89 | 70.08 | +0.09% | 1.82x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1466.25 | 67.93 | +0.18% | 1.37x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | XLM/USD | 0.124364 | 66.77 | -0.06% | 4.22x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | FLR/USD | 0.004225 | 64.56 | +0.84% | 0.95x | MODERATE 57/100 | VERY_HIGH 80/100 | Watch |
| 7 | XBT/USD | 47744.8 | 61.02 | +0.11% | 0.34x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | DGAI/USD | 0.79021 | 58.93 | +0.04% | 0.82x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 39 | 55.31 | -0.18% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | AVAX/USD | 5.815 | 53.26 | +0.22% | 0.56x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.271615 | 50.70 | +0.02% | 1.07x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 60.09 | 49.97 | -0.17% | 0.42x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78452 | 74.28 | +0.29% | 2.37x | 23779 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1466.25 | 66.81 | +0.18% | 1.37x | 33345 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 57.91 | 65.06 | +0.09% | 1.82x | 33333 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD | 450.7 | 54.57 | +0.12% | 1.28x | 2913 | MODERATE 52/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XRP/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

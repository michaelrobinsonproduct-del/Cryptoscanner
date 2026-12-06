# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:23:04.281837+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47606883274
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d5b4611abc856757fca187ee44be33bbf542ab71 (atomic ledger/results publication)
**Ledger generation:** 3198 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1398.93 | 84.095 | 91.448 | +5.35% | +0.03% | 0.25x | 2.0 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 259.86 | 82.780 | 88.135 | +4.98% | -0.24% | 0.58x | 3.5 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.45 | 79.423 | 84.979 | +4.63% | +0.38% | 0.26x | 4.9 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 59.17 | 79.023 | 86.586 | +4.63% | -0.03% | 0.26x | 1.7 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TRX/USD | 0.257315 | 73.567 | 59.068 | +1.01% | -0.10% | 66.19x | 4.3 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 440.98 | 70.941 | 76.241 | +3.82% | +0.16% | 0.39x | 4.3 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 44354.6 | 70.102 | 76.134 | +3.08% | +0.16% | 0.32x | 0.9 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEAQ/USD | 0.02011 | 67.641 | 70.893 | +6.57% | +1.06% | 0.15x | 9.9 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.465 | 63.942 | 66.037 | +2.21% | -0.33% | 0.95x | 3.7 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 147.8659 | 63.230 | 70.629 | +2.59% | +0.21% | 0.16x | 5.1 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.045457 | 63.160 | 69.773 | +2.17% | +0.16% | 0.26x | 0.9 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DRV/USD | 0.34823 | 62.958 | 71.388 | +5.66% | -0.12% | 0.22x | 12.6 | 2026-12-06T04:22:58.201658+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.448 | 1398.93 | +0.03% | 0.25x |
| 2 | XMR/USD | 88.135 | 259.86 | -0.24% | 0.58x |
| 3 | SOL/USD | 86.586 | 59.17 | -0.03% | 0.26x |
| 4 | HYPE/USD | 84.979 | 61.45 | +0.38% | 0.26x |
| 5 | BNB/USD | 76.241 | 440.98 | +0.16% | 0.39x |
| 6 | XBT/USD | 76.134 | 44354.6 | +0.16% | 0.32x |
| 7 | DRV/USD | 71.388 | 0.34823 | -0.12% | 0.22x |
| 8 | PEAQ/USD | 70.893 | 0.02011 | +1.06% | 0.15x |
| 9 | TAO/USD | 70.629 | 147.8659 | +0.21% | 0.16x |
| 10 | XDG/USD | 69.773 | 0.045457 | +0.16% | 0.26x |
| 11 | AVAX/USD | 66.037 | 5.465 | -0.33% | 0.95x |
| 12 | TRX/USD | 59.068 | 0.257315 | -0.10% | 66.19x |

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

- Persisted scans: 3198; predictions: 29337; observations: 1939532.
- Matured sampled outcomes across 1/6/24/48h: 82056; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 479 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47606883274 · **Generation:** 3198 · **Legacy run:** 47606883274
**Main quote time:** 2026-12-06T04:23:04.281837+00:00 · **Legacy report time:** 2026-12-06T04:23:34.069814+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1398.93 | 84.10 | +0.03% | 0.25x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD | 259.86 | 82.78 | -0.24% | 0.58x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 61.45 | 79.42 | +0.38% | 0.26x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 59.17 | 79.02 | -0.03% | 0.26x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 5 | TRX/USD | 0.257315 | 73.57 | -0.10% | 66.19x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 440.98 | 70.94 | +0.16% | 0.39x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 44354.6 | 70.10 | +0.16% | 0.32x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEAQ/USD | 0.02011 | 67.64 | +1.06% | 0.15x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 9 | AVAX/USD | 5.465 | 63.94 | -0.33% | 0.95x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 147.8659 | 63.23 | +0.21% | 0.16x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.045457 | 63.16 | +0.16% | 0.26x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | DRV/USD | 0.34823 | 62.96 | -0.12% | 0.22x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

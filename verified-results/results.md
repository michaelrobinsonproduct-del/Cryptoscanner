# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T05:45:21.799561+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50233273359
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2381bf5bcd934c57047b33c20e81d4d6b449b2f3 (atomic ledger/results publication)
**Ledger generation:** 4560 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00825 | 65.719 | 67.862 | +3.51% | +0.86% | 0.36x | 12.2 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2551 | 64.680 | 60.722 | +1.13% | +0.86% | 0.96x | 4.4 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.34 | 64.509 | 62.715 | +1.33% | +0.59% | 0.89x | 3.2 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LINK/USD | 7.5473 | 62.365 | 61.398 | +1.32% | +0.83% | 0.68x | 5.6 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 159.5955 | 61.936 | 54.846 | +0.31% | +0.78% | 1.32x | 4.6 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10389 | 58.085 | 62.252 | +1.79% | +0.73% | 0.22x | 10.6 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TRX/USD | 0.279728 | 56.119 | 44.178 | +0.55% | -0.01% | 2.20x | 0.0 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5621 | 54.292 | 58.363 | +0.73% | +0.45% | 0.37x | 3.6 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2261 | 53.831 | 54.556 | +2.17% | +1.30% | 0.28x | 8.8 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5748 | 44.855 | 45.287 | +0.91% | +0.52% | 0.69x | 1.7 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AUD/USD | 0.64708 | 43.952 | 42.085 | +0.39% | +0.09% | 1.14x | 1.1 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CC/USD | 0.07394 | 43.950 | 44.100 | +1.02% | +0.48% | 0.75x | 5.4 | 2026-12-18T05:45:14.161985+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 67.862 | 0.00825 | +0.86% | 0.36x |
| 2 | HYPE/USD | 62.715 | 63.34 | +0.59% | 0.89x |
| 3 | ALGO/USD | 62.252 | 0.10389 | +0.73% | 0.22x |
| 4 | LINK/USD | 61.398 | 7.5473 | +0.83% | 0.68x |
| 5 | NEAR/USD | 60.722 | 2.2551 | +0.86% | 0.96x |
| 6 | SUI/USD | 58.363 | 0.5621 | +0.45% | 0.37x |
| 7 | TAO/USD | 54.846 | 159.5955 | +0.78% | 1.32x |
| 8 | WLD/USD | 54.556 | 0.2261 | +1.30% | 0.28x |
| 9 | DOT/USD | 45.287 | 0.5748 | +0.52% | 0.69x |
| 10 | TRX/USD | 44.178 | 0.279728 | -0.01% | 2.20x |
| 11 | CC/USD | 44.100 | 0.07394 | +0.48% | 0.75x |
| 12 | AUD/USD | 42.085 | 0.64708 | +0.09% | 1.14x |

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

- Persisted scans: 4560; predictions: 44589; observations: 2755939.
- Matured sampled outcomes across 1/6/24/48h: 133090; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50233273359 · **Generation:** 4560 · **Legacy run:** 50233273359
**Main quote time:** 2026-12-18T05:45:21.799561+00:00 · **Legacy report time:** 2026-12-18T05:46:01.405848+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00825 | 65.72 | +0.86% | 0.36x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 2.2551 | 64.68 | +0.86% | 0.96x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 63.34 | 64.51 | +0.59% | 0.89x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD | 7.5473 | 62.37 | +0.83% | 0.68x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 159.5955 | 61.94 | +0.78% | 1.32x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | ALGO/USD | 0.10389 | 58.09 | +0.73% | 0.22x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 7 | TRX/USD | 0.279728 | 56.12 | -0.01% | 2.20x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.5621 | 54.29 | +0.45% | 0.37x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | WLD/USD | 0.2261 | 53.83 | +1.30% | 0.28x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5748 | 44.86 | +0.52% | 0.69x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | AUD/USD | 0.64708 | 43.95 | +0.09% | 1.14x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | CC/USD | 0.07394 | 43.95 | +0.48% | 0.75x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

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

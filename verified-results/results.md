# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T17:56:50.489711+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47549691233
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 631497d6ef76882c99445af1a08256c6c932695c (atomic ledger/results publication)
**Ledger generation:** 3151 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.995e-06 | 97.998 | 94.990 | +7.70% | +0.10% | 1.25x | 10.0 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.110295 | 90.383 | 96.360 | +6.32% | -0.02% | 0.41x | 5.7 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0908 | 90.223 | 94.487 | +6.82% | +0.44% | 0.35x | 11.0 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04662 | 88.670 | 94.198 | +5.91% | -0.60% | 0.75x | 4.3 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7435 | 76.757 | 75.092 | +7.88% | +0.77% | 0.78x | 13.5 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04278 | 70.662 | 75.057 | +6.95% | -0.05% | 0.58x | 11.7 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | PONS/USD | 0.0841 | 69.857 | 67.827 | +6.05% | +0.72% | 0.84x | 11.9 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | TON/USD | 0.769 | 69.521 | 73.922 | +11.94% | +0.13% | 0.49x | 26.1 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.07475 | 69.319 | 69.790 | +9.22% | -0.28% | 1.09x | 30.7 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | UNI/USD | 3.7883 | 67.784 | 65.592 | +1.87% | +0.14% | 1.15x | 5.0 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CC/USD | 0.06666 | 66.421 | 69.330 | +3.27% | +0.74% | 0.34x | 9.0 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5666 | 65.204 | 68.121 | +2.13% | +0.02% | 0.70x | 3.5 | 2026-12-05T17:56:43.689875+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 96.360 | 0.110295 | -0.02% | 0.41x |
| 2 | PEPE/USD | 94.990 | 2.995e-06 | +0.10% | 1.25x |
| 3 | ENA/USD | 94.487 | 0.0908 | +0.44% | 0.35x |
| 4 | HBAR/USD | 94.198 | 0.04662 | -0.60% | 0.75x |
| 5 | TRUMP/USD | 75.092 | 0.7435 | +0.77% | 0.78x |
| 6 | SKY/USD | 75.057 | 0.04278 | -0.05% | 0.58x |
| 7 | TON/USD | 73.922 | 0.769 | +0.13% | 0.49x |
| 8 | USELESS/USD | 69.790 | 0.07475 | -0.28% | 1.09x |
| 9 | CC/USD | 69.330 | 0.06666 | +0.74% | 0.34x |
| 10 | SUI/USD | 68.121 | 0.5666 | +0.02% | 0.70x |
| 11 | PONS/USD | 67.827 | 0.0841 | +0.72% | 0.84x |
| 12 | UNI/USD | 65.592 | 3.7883 | +0.14% | 1.15x |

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

- Persisted scans: 3151; predictions: 28777; observations: 1911003.
- Matured sampled outcomes across 1/6/24/48h: 79892; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 424 (sampled only; not a success-rate estimate).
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

**Writer:** 47549691233 · **Generation:** 3151 · **Legacy run:** 47549691233
**Main quote time:** 2026-12-05T17:56:50.489711+00:00 · **Legacy report time:** 2026-12-05T17:57:19.876405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 2.995e-06 | 98.00 | +0.10% | 1.25x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.110295 | 90.38 | -0.02% | 0.41x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD | 0.0908 | 90.22 | +0.44% | 0.35x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 4 | HBAR/USD | 0.04662 | 88.67 | -0.60% | 0.75x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | TRUMP/USD | 0.7435 | 76.76 | +0.77% | 0.78x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 6 | SKY/USD | 0.04278 | 70.66 | -0.05% | 0.58x | WEAK 35/100 | EXTREME 87/100 | Do nothing |
| 7 | PONS/USD | 0.0841 | 69.86 | +0.72% | 0.84x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 8 | TON/USD | 0.769 | 69.52 | +0.13% | 0.49x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 9 | USELESS/USD | 0.07475 | 69.32 | -0.28% | 1.09x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 10 | UNI/USD | 3.7883 | 67.78 | +0.14% | 1.15x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | CC/USD | 0.06666 | 66.42 | +0.74% | 0.34x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5666 | 65.20 | +0.02% | 0.70x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.193 | 92.16 | +1.93% | 1.34x | 20232 | STRONG 76/100 | HIGH 67/100 | Watch |
| 2 | PEPE/USD ⭐ | 2.986e-06 | 86.30 | +0.10% | 1.25x | 17161 | STRONG 73/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

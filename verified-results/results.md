# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T01:50:32.773693+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50203584087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 866d729b0169b932e0e7efdf4fd22016bf6e3707 (atomic ledger/results publication)
**Ledger generation:** 4544 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1186 | 84.579 | 69.579 | +2.68% | +0.00% | 2.50x | 8.4 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5705 | 81.674 | 69.805 | +2.24% | +0.09% | 2.14x | 1.8 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.77185 | 69.423 | 64.617 | +1.38% | +0.00% | 1.48x | 0.1 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ADA/USD | 0.130155 | 69.162 | 70.630 | +2.52% | +0.10% | 0.80x | 4.0 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 45310.6 | 63.572 | 63.369 | +1.20% | +0.01% | 1.02x | 0.0 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.264 | 60.809 | 64.190 | +1.53% | +0.17% | 0.58x | 3.1 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.119801 | 60.294 | 62.506 | +1.08% | -0.07% | 0.81x | 0.1 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.95 | 59.650 | 59.133 | +0.70% | -0.11% | 1.11x | 1.6 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SOL/USD | 56.29 | 57.502 | 57.360 | +0.46% | +0.04% | 1.00x | 1.8 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.03576 | 56.282 | 59.694 | +2.17% | +0.08% | 0.62x | 5.6 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0463047 | 55.364 | 62.260 | +1.49% | -0.06% | 0.34x | 1.4 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1451.15 | 54.656 | 62.632 | +1.10% | -0.02% | 0.21x | 0.1 | 2026-12-18T01:50:24.859912+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ADA/USD | 70.630 | 0.130155 | +0.10% | 0.80x |
| 2 | SUI/USD | 69.805 | 0.5705 | +0.09% | 2.14x |
| 3 | ENA/USD | 69.579 | 0.1186 | +0.00% | 2.50x |
| 4 | XRP/USD | 64.617 | 0.77185 | +0.00% | 1.48x |
| 5 | NEAR/USD | 64.190 | 2.264 | +0.17% | 0.58x |
| 6 | XBT/USD | 63.369 | 45310.6 | +0.01% | 1.02x |
| 7 | ETH/USD | 62.632 | 1451.15 | -0.02% | 0.21x |
| 8 | XLM/USD | 62.506 | 0.119801 | -0.07% | 0.81x |
| 9 | XDG/USD | 62.260 | 0.0463047 | -0.06% | 0.34x |
| 10 | NIGHT/USD | 59.694 | 0.03576 | +0.08% | 0.62x |
| 11 | HYPE/USD | 59.133 | 62.95 | -0.11% | 1.11x |
| 12 | SOL/USD | 57.360 | 56.29 | +0.04% | 1.00x |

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

- Persisted scans: 4544; predictions: 44400; observations: 2746355.
- Matured sampled outcomes across 1/6/24/48h: 132239; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 993 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50203584087 · **Generation:** 4544 · **Legacy run:** 50203584087
**Main quote time:** 2026-12-18T01:50:32.773693+00:00 · **Legacy report time:** 2026-12-18T01:51:01.902459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1186 | 84.58 | +0.00% | 2.50x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5705 | 81.67 | +0.09% | 2.14x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.77185 | 69.42 | +0.00% | 1.48x | STRONG 70/100 | HIGH 55/100 | Watch |
| 4 | ADA/USD | 0.130155 | 69.16 | +0.10% | 0.80x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 45310.6 | 63.57 | +0.01% | 1.02x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD | 2.264 | 60.81 | +0.17% | 0.58x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD | 0.119801 | 60.29 | -0.07% | 0.81x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 62.95 | 59.65 | -0.11% | 1.11x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | SOL/USD | 56.29 | 57.50 | +0.04% | 1.00x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | NIGHT/USD | 0.03576 | 56.28 | +0.08% | 0.62x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0463047 | 55.36 | -0.06% | 0.34x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ETH/USD | 1451.15 | 54.66 | -0.02% | 0.21x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD | 0.0928 | 80.17 | +0.76% | 2.10x | 3098 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5703 | 72.77 | +0.09% | 2.14x | 9085 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

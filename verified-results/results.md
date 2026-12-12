# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T11:00:51.870711+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48965691435
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c039d34a6a7953f01107b9f5ddf298015ab861c0 (atomic ledger/results publication)
**Ledger generation:** 3893 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 744.46 | 77.908 | 80.794 | +3.84% | -0.25% | 0.84x | 2.2 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1462.29 | 64.845 | 61.484 | +0.93% | +0.13% | 1.27x | 0.1 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 47665.4 | 61.217 | 65.918 | +1.56% | +0.17% | 0.45x | 0.0 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | BNB/USD | 450.1 | 57.627 | 41.859 | +1.03% | +0.15% | 2.88x | 1.6 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78069 | 57.315 | 60.904 | +0.85% | +0.10% | 0.59x | 0.1 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 57.93 | 57.108 | 61.957 | +1.12% | +0.00% | 0.52x | 1.7 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0476875 | 56.345 | 44.834 | +0.86% | +0.14% | 2.08x | 0.6 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.270561 | 55.215 | 47.338 | +1.09% | +0.04% | 1.77x | 2.1 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5823 | 53.282 | 53.713 | +0.88% | +0.05% | 0.93x | 1.7 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 60.03 | 51.500 | 55.908 | +0.37% | +0.08% | 0.52x | 3.3 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.78558 | 50.692 | 54.993 | +2.29% | -0.50% | 0.82x | 10.4 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | LTC/USD | 38.77 | 49.642 | 54.412 | +0.28% | -0.10% | 0.57x | 5.2 | 2026-12-12T11:00:42.340467+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.794 | 744.46 | -0.25% | 0.84x |
| 2 | XBT/USD | 65.918 | 47665.4 | +0.17% | 0.45x |
| 3 | SOL/USD | 61.957 | 57.93 | +0.00% | 0.52x |
| 4 | ETH/USD | 61.484 | 1462.29 | +0.13% | 1.27x |
| 5 | XRP/USD | 60.904 | 0.78069 | +0.10% | 0.59x |
| 6 | HYPE/USD | 55.908 | 60.03 | +0.08% | 0.52x |
| 7 | DGAI/USD | 54.993 | 0.78558 | -0.50% | 0.82x |
| 8 | LTC/USD | 54.412 | 38.77 | -0.10% | 0.57x |
| 9 | SUI/USD | 53.713 | 0.5823 | +0.05% | 0.93x |
| 10 | TRX/USD | 47.338 | 0.270561 | +0.04% | 1.77x |
| 11 | XDG/USD | 44.834 | 0.0476875 | +0.14% | 2.08x |
| 12 | BNB/USD | 41.859 | 450.1 | +0.15% | 2.88x |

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

- Persisted scans: 3893; predictions: 36953; observations: 2355978.
- Matured sampled outcomes across 1/6/24/48h: 106951; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 807 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48965691435 · **Generation:** 3893 · **Legacy run:** 48965691435
**Main quote time:** 2026-12-12T11:00:51.870711+00:00 · **Legacy report time:** 2026-12-12T11:01:36.525025+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 744.46 | 77.91 | -0.25% | 0.84x | WEAK 44/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD ⭐ | 1462.29 | 64.84 | +0.13% | 1.27x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 47665.4 | 61.22 | +0.17% | 0.45x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 4 | BNB/USD | 450.1 | 57.63 | +0.15% | 2.88x | STRONG 74/100 | HIGH 60/100 | Watch |
| 5 | XRP/USD | 0.78069 | 57.31 | +0.10% | 0.59x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 57.93 | 57.11 | +0.00% | 0.52x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0476875 | 56.34 | +0.14% | 2.08x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.270561 | 55.22 | +0.04% | 1.77x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD | 0.5823 | 53.28 | +0.05% | 0.93x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 60.03 | 51.50 | +0.08% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | DGAI/USD | 0.78558 | 50.69 | -0.50% | 0.82x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | LTC/USD | 38.77 | 49.64 | -0.10% | 0.57x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1461.17 | 63.58 | +0.13% | 1.27x | 33990 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0476974 | 56.63 | +0.14% | 2.08x | 4272 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:44:16.563198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47036869372
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 4b6b6b683fd6bd0b11b70075c8417d31adfe3056 (atomic ledger/results publication)
**Ledger generation:** 2819 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10416 | 73.995 | 69.636 | +7.53% | +0.08% | 1.40x | 26.8 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SPK/USD | 0.014175 | 73.058 | 61.076 | +5.84% | +1.54% | 1.43x | 21.2 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XMR/USD | 391.49 | 69.736 | 56.574 | +0.75% | +0.05% | 2.29x | 5.9 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1653.64 | 67.270 | 58.488 | +0.50% | -0.19% | 1.97x | 0.1 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 70.97 | 67.171 | 59.162 | +0.70% | -0.03% | 1.81x | 1.4 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 3.2307 | 63.504 | 73.174 | +2.84% | -0.87% | 0.47x | 3.4 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04851 | 58.917 | 54.531 | +1.74% | +0.02% | 1.43x | 4.1 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002851 | 57.085 | 42.435 | +0.96% | -0.07% | 6.23x | 3.5 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 64.37 | 55.760 | 55.409 | +0.28% | -0.05% | 1.06x | 3.1 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.415e-06 | 51.467 | 49.295 | +1.88% | +0.00% | 1.22x | 8.8 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SENT/USD | 0.026697 | 51.371 | 43.350 | +1.95% | +0.86% | 1.37x | 4.1 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ADA/USD | 0.144726 | 43.086 | 49.577 | +0.77% | +0.06% | 0.32x | 5.1 | 2026-12-03T04:44:08.215847+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 73.174 | 3.2307 | -0.87% | 0.47x |
| 2 | USELESS/USD | 69.636 | 0.10416 | +0.08% | 1.40x |
| 3 | SPK/USD | 61.076 | 0.014175 | +1.54% | 1.43x |
| 4 | SOL/USD | 59.162 | 70.97 | -0.03% | 1.81x |
| 5 | ETH/USD | 58.488 | 1653.64 | -0.19% | 1.97x |
| 6 | XMR/USD | 56.574 | 391.49 | +0.05% | 2.29x |
| 7 | HYPE/USD | 55.409 | 64.37 | -0.05% | 1.06x |
| 8 | NIGHT/USD | 54.531 | 0.04851 | +0.02% | 1.43x |
| 9 | ADA/USD | 49.577 | 0.144726 | +0.06% | 0.32x |
| 10 | PEPE/USD | 49.295 | 3.415e-06 | +0.00% | 1.22x |
| 11 | SENT/USD | 43.350 | 0.026697 | +0.86% | 1.37x |
| 12 | PUMP/USD | 42.435 | 0.002851 | -0.07% | 6.23x |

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

- Persisted scans: 2819; predictions: 25869; observations: 1709679.
- Matured sampled outcomes across 1/6/24/48h: 72071; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 379 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47036869372 · **Generation:** 2819 · **Legacy run:** 47036869372
**Main quote time:** 2026-12-03T04:44:16.563198+00:00 · **Legacy report time:** 2026-12-03T04:45:15.504809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10416 | 74.00 | +0.08% | 1.40x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 2 | SPK/USD ⭐ | 0.014175 | 73.06 | +1.54% | 1.43x | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 3 | XMR/USD | 391.49 | 69.74 | +0.05% | 2.29x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1653.64 | 67.27 | -0.19% | 1.97x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 70.97 | 67.17 | -0.03% | 1.81x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD | 3.2307 | 63.50 | -0.87% | 0.47x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD | 0.04851 | 58.92 | +0.02% | 1.43x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 8 | PUMP/USD | 0.002851 | 57.08 | -0.07% | 6.23x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 64.37 | 55.76 | -0.05% | 1.06x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD | 3.415e-06 | 51.47 | +0.00% | 1.22x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | SENT/USD ⭐ | 0.026697 | 51.37 | +0.86% | 1.37x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | ADA/USD | 0.144726 | 43.09 | +0.06% | 0.32x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPK/USD ⭐ | 0.014175 | 71.65 | +1.71% | 1.86x | 1752 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 2 | SENT/USD ⭐ | 0.026697 | 50.25 | +0.12% | 1.86x | 7447 | STRONG 70/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SPK/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

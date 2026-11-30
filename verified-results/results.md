# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:04:10.779155+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46363233354
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 7aaa9b2687da9fd5ba90350e5cb85ee2704d4425 (atomic ledger/results publication)
**Ledger generation:** 2406 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9789 | 73.330 | 59.367 | +0.84% | -0.21% | 7.97x | 3.0 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.528e-06 | 65.402 | 53.368 | +1.64% | -0.59% | 6.92x | 5.7 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94155 | 58.026 | 57.518 | +0.41% | -0.12% | 1.11x | 0.6 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 758.5 | 56.245 | 60.624 | +1.08% | -0.55% | 0.84x | 3.8 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | HYPE/USD | 66.71 | 54.023 | 62.320 | +1.26% | -0.55% | 0.45x | 3.0 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1670.22 | 53.109 | 61.604 | +0.95% | -0.13% | 0.22x | 0.1 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SOL/USD | 71.65 | 51.679 | 57.541 | +0.46% | -0.07% | 0.45x | 1.4 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | AAVE/USD | 92.53 | 45.385 | 41.237 | +1.00% | -0.13% | 1.48x | 5.4 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SENT/USD | 0.024447 | 41.401 | 44.840 | +2.48% | +0.48% | 0.42x | 7.0 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | DOT/USD | 0.6326 | 35.246 | 33.954 | +0.30% | +0.06% | 1.10x | 1.6 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | AERO/USD | 0.3832 | 32.791 | 35.874 | +0.95% | +0.26% | 0.56x | 5.2 | 2026-11-30T06:04:04.826159+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 62.320 | 66.71 | -0.55% | 0.45x |
| 2 | ETH/USD | 61.604 | 1670.22 | -0.13% | 0.22x |
| 3 | ZEC/USD | 60.624 | 758.5 | -0.55% | 0.84x |
| 4 | NEAR/USD | 59.367 | 2.9789 | -0.21% | 7.97x |
| 5 | SOL/USD | 57.541 | 71.65 | -0.07% | 0.45x |
| 6 | XRP/USD | 57.518 | 0.94155 | -0.12% | 1.11x |
| 7 | PEPE/USD | 53.368 | 3.528e-06 | -0.59% | 6.92x |
| 8 | SENT/USD | 44.840 | 0.024447 | +0.48% | 0.42x |
| 9 | AAVE/USD | 41.237 | 92.53 | -0.13% | 1.48x |
| 10 | AERO/USD | 35.874 | 0.3832 | +0.26% | 0.56x |
| 11 | DOT/USD | 33.954 | 0.6326 | +0.06% | 1.10x |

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

- Persisted scans: 2406; predictions: 21220; observations: 1457668.
- Matured sampled outcomes across 1/6/24/48h: 54657; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46363233354 · **Generation:** 2406 · **Legacy run:** 46363233354
**Main quote time:** 2026-11-30T06:04:10.779155+00:00 · **Legacy report time:** 2026-11-30T06:04:56.299522+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9789 | 73.33 | -0.21% | 7.97x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.528e-06 | 65.40 | -0.59% | 6.92x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.94155 | 58.03 | -0.12% | 1.11x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 758.5 | 56.24 | -0.55% | 0.84x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | HYPE/USD | 66.71 | 54.02 | -0.55% | 0.45x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ETH/USD | 1670.22 | 53.11 | -0.13% | 0.22x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SOL/USD | 71.65 | 51.68 | -0.07% | 0.45x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | AAVE/USD | 92.53 | 45.39 | -0.13% | 1.48x | WEAK 43/100 | HIGH 61/100 | Watch |
| 9 | SENT/USD | 0.024447 | 41.40 | +0.48% | 0.42x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 10 | DOT/USD | 0.6326 | 35.25 | +0.06% | 1.10x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | AERO/USD | 0.3832 | 32.79 | +0.26% | 0.56x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.9325 | 59.66 | +0.38% | 2.37x | 1612 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

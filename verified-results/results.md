# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T06:38:35.266834+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46234093585
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c1654891e7da3765019574580dc58a376bbcd352 (atomic ledger/results publication)
**Ledger generation:** 2265 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05556 | 83.791 | 89.048 | +5.51% | -0.02% | 0.48x | 9.0 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 722.69 | 59.992 | 57.261 | +0.48% | -0.67% | 1.61x | 2.2 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRX/USD | 0.300819 | 53.580 | 38.568 | +0.45% | +0.00% | 4.35x | 0.2 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 4 | XBT/USD | 59496.6 | 53.097 | 57.038 | +0.29% | +0.04% | 0.59x | 0.0 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 70.86 | 52.637 | 58.069 | +0.54% | +0.04% | 0.44x | 1.4 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1650.58 | 50.249 | 56.892 | +0.27% | +0.07% | 0.30x | 0.1 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.07 | 48.949 | 58.113 | +0.56% | -0.52% | 0.34x | 1.6 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LINK/USD | 9.23457 | 48.486 | 57.028 | +2.15% | -0.12% | 0.21x | 2.9 | 2026-11-29T06:38:29.052691+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.048 | 0.05556 | -0.02% | 0.48x |
| 2 | HYPE/USD | 58.113 | 63.07 | -0.52% | 0.34x |
| 3 | SOL/USD | 58.069 | 70.86 | +0.04% | 0.44x |
| 4 | ZEC/USD | 57.261 | 722.69 | -0.67% | 1.61x |
| 5 | XBT/USD | 57.038 | 59496.6 | +0.04% | 0.59x |
| 6 | LINK/USD | 57.028 | 9.23457 | -0.12% | 0.21x |
| 7 | ETH/USD | 56.892 | 1650.58 | +0.07% | 0.30x |
| 8 | TRX/USD | 38.568 | 0.300819 | +0.00% | 4.35x |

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

- Persisted scans: 2265; predictions: 19880; observations: 1371799.
- Matured sampled outcomes across 1/6/24/48h: 49675; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46234093585 · **Generation:** 2265 · **Legacy run:** 46234093585
**Main quote time:** 2026-11-29T06:38:35.266834+00:00 · **Legacy report time:** 2026-11-29T06:39:35.097771+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05556 | 83.79 | -0.02% | 0.48x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 722.69 | 59.99 | -0.67% | 1.61x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 3 | TRX/USD | 0.300819 | 53.58 | +0.00% | 4.35x | STRONG 72/100 | HIGH 60/100 | Watch |
| 4 | XBT/USD | 59496.6 | 53.10 | +0.04% | 0.59x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 70.86 | 52.64 | +0.04% | 0.44x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1650.58 | 50.25 | +0.07% | 0.30x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 63.07 | 48.95 | -0.52% | 0.34x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LINK/USD | 9.23457 | 48.49 | -0.12% | 0.21x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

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

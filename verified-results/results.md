# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:11:55.676795+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46344265346
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 49c2d70d6687956cdd2ba728bf496fdd39c426ea (atomic ledger/results publication)
**Ledger generation:** 2389 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 60394.6 | 74.861 | 60.136 | +0.73% | -0.05% | 2.81x | 0.0 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.55e-06 | 72.841 | 60.647 | +2.28% | -0.56% | 8.71x | 5.6 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 71.99 | 66.891 | 60.882 | +0.94% | +0.08% | 1.56x | 1.4 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AVAX/USD | 6.443 | 61.769 | 46.070 | +0.89% | +0.14% | 5.56x | 3.1 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1673.25 | 59.635 | 62.886 | +1.13% | +0.13% | 0.61x | 0.1 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 767.25 | 58.842 | 67.571 | +2.24% | -0.15% | 0.20x | 6.3 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 66.23 | 57.508 | 57.209 | +0.53% | +0.30% | 0.88x | 3.0 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.05472 | 57.501 | 66.194 | +5.51% | -0.35% | 0.30x | 7.3 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.94275 | 55.469 | 58.308 | +0.53% | -0.15% | 0.79x | 0.8 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LINK/USD | 9.18381 | 52.976 | 52.288 | +0.40% | -0.02% | 1.08x | 3.0 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9819 | 52.425 | 59.574 | +0.94% | -0.32% | 0.45x | 4.0 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0578122 | 52.125 | 57.741 | +0.65% | +0.05% | 0.41x | 0.6 | 2026-11-30T03:11:47.561465+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 67.571 | 767.25 | -0.15% | 0.20x |
| 2 | ZAMA/USD | 66.194 | 0.05472 | -0.35% | 0.30x |
| 3 | ETH/USD | 62.886 | 1673.25 | +0.13% | 0.61x |
| 4 | SOL/USD | 60.882 | 71.99 | +0.08% | 1.56x |
| 5 | PEPE/USD | 60.647 | 3.55e-06 | -0.56% | 8.71x |
| 6 | XBT/USD | 60.136 | 60394.6 | -0.05% | 2.81x |
| 7 | NEAR/USD | 59.574 | 2.9819 | -0.32% | 0.45x |
| 8 | XRP/USD | 58.308 | 0.94275 | -0.15% | 0.79x |
| 9 | XDG/USD | 57.741 | 0.0578122 | +0.05% | 0.41x |
| 10 | HYPE/USD | 57.209 | 66.23 | +0.30% | 0.88x |
| 11 | LINK/USD | 52.288 | 9.18381 | -0.02% | 1.08x |
| 12 | AVAX/USD | 46.070 | 6.443 | +0.14% | 5.56x |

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

- Persisted scans: 2389; predictions: 21017; observations: 1447315.
- Matured sampled outcomes across 1/6/24/48h: 53957; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46344265346 · **Generation:** 2389 · **Legacy run:** 46344265346
**Main quote time:** 2026-11-30T03:11:55.676795+00:00 · **Legacy report time:** 2026-11-30T03:13:00.650057+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 60394.6 | 74.86 | -0.05% | 2.81x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.55e-06 | 72.84 | -0.56% | 8.71x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD ⭐ | 71.99 | 66.89 | +0.08% | 1.56x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | AVAX/USD ⭐ | 6.443 | 61.77 | +0.14% | 5.56x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1673.25 | 59.64 | +0.13% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 767.25 | 58.84 | -0.15% | 0.20x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 66.23 | 57.51 | +0.30% | 0.88x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | ZAMA/USD | 0.05472 | 57.50 | -0.35% | 0.30x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 9 | XRP/USD | 0.94275 | 55.47 | -0.15% | 0.79x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | LINK/USD | 9.18381 | 52.98 | -0.02% | 1.08x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | NEAR/USD | 2.9819 | 52.42 | -0.32% | 0.45x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0578122 | 52.13 | +0.05% | 0.41x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 72.02 | 63.49 | +0.08% | 1.56x | 38574 | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | AVAX/USD ⭐ | 6.451 | 61.37 | +0.14% | 5.56x | 4412 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

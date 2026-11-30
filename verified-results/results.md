# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T17:04:33.700132+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46468195816
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b32f343a1b0890c82b4a6513b94c2a53a662aae1 (atomic ledger/results publication)
**Ledger generation:** 2470 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01723 | 79.937 | 70.582 | +9.89% | +1.41% | 1.23x | 11.6 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | ZEC/USD | 776.74 | 77.550 | 75.044 | +3.51% | +0.94% | 0.78x | 9.0 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04914 | 59.708 | 64.112 | +4.89% | +0.49% | 0.32x | 12.2 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9746 | 56.672 | 55.994 | +0.69% | +0.33% | 0.90x | 7.7 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024604 | 51.317 | 49.258 | +3.14% | +1.24% | 0.58x | 6.9 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0580355 | 50.927 | 58.103 | +1.04% | +0.47% | 0.05x | 5.0 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SHIB/USD | 3.644e-06 | 49.962 | 37.910 | +1.53% | -0.05% | 2.23x | 10.9 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | DRV/USD | 0.37302 | 48.617 | 33.322 | +0.51% | +0.06% | 3.76x | 10.7 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XNY/USD | 0.004798 | 48.455 | 65.439 | +7.22% | -2.63% | 0.62x | 20.8 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | BEAM/USD | 0.003305 | 41.838 | 58.056 | +9.29% | -1.76% | 0.26x | 36.4 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | QNT/USD | 136.57 | 37.814 | 40.289 | +0.39% | +0.22% | 0.64x | 6.6 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.07504 | 37.599 | 37.177 | +0.93% | +0.50% | 0.79x | 9.3 | 2026-11-30T17:04:25.650220+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 75.044 | 776.74 | +0.94% | 0.78x |
| 2 | 2Z/USD | 70.582 | 0.01723 | +1.41% | 1.23x |
| 3 | XNY/USD | 65.439 | 0.004798 | -2.63% | 0.62x |
| 4 | SKY/USD | 64.112 | 0.04914 | +0.49% | 0.32x |
| 5 | XDG/USD | 58.103 | 0.0580355 | +0.47% | 0.05x |
| 6 | BEAM/USD | 58.056 | 0.003305 | -1.76% | 0.26x |
| 7 | NEAR/USD | 55.994 | 2.9746 | +0.33% | 0.90x |
| 8 | SENT/USD | 49.258 | 0.024604 | +1.24% | 0.58x |
| 9 | QNT/USD | 40.289 | 136.57 | +0.22% | 0.64x |
| 10 | SHIB/USD | 37.910 | 3.644e-06 | -0.05% | 2.23x |
| 11 | CC/USD | 37.177 | 0.07504 | +0.50% | 0.79x |
| 12 | DRV/USD | 33.322 | 0.37302 | +0.06% | 3.76x |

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

- Persisted scans: 2470; predictions: 21982; observations: 1496648.
- Matured sampled outcomes across 1/6/24/48h: 57021; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46468195816 · **Generation:** 2470 · **Legacy run:** 46468195816
**Main quote time:** 2026-11-30T17:04:33.700132+00:00 · **Legacy report time:** 2026-11-30T17:05:27.209956+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.01723 | 79.94 | +1.41% | 1.23x | STRONG 80/100 | VERY_HIGH 80/100 | Watch |
| 2 | ZEC/USD | 776.74 | 77.55 | +0.94% | 0.78x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | SKY/USD | 0.04914 | 59.71 | +0.49% | 0.32x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 4 | NEAR/USD | 2.9746 | 56.67 | +0.33% | 0.90x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | SENT/USD | 0.024604 | 51.32 | +1.24% | 0.58x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0580355 | 50.93 | +0.47% | 0.05x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | SHIB/USD | 3.644e-06 | 49.96 | -0.05% | 2.23x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 8 | DRV/USD | 0.37302 | 48.62 | +0.06% | 3.76x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 9 | XNY/USD | 0.004798 | 48.46 | -2.63% | 0.62x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 10 | BEAM/USD | 0.003305 | 41.84 | -1.76% | 0.26x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 11 | QNT/USD | 136.57 | 37.81 | +0.22% | 0.64x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.07504 | 37.60 | +0.50% | 0.79x | MODERATE 49/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ME/USD | 0.0335 | 72.35 | +0.39% | 1.49x | 2457 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 2 | 2Z/USD ⭐ | 0.01723 | 70.72 | +1.65% | 1.41x | 1835 | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 3 | XDG/USD ⭐ | 0.0580896 | 59.76 | +0.76% | 1.30x | 7293 | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | ZEREBRO/USD | 0.02139 | 57.11 | +0.52% | 1.08x | 1047 | MODERATE 49/100 | EXTREME 96/100 | Do nothing |

**Same-run overlap:** 2Z/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

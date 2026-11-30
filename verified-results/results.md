# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T15:29:40.140773+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46449968167
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5e028f5b1244669a983482b6613599602756853f (atomic ledger/results publication)
**Ledger generation:** 2461 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.005726 | 106.268 | 69.411 | +5.80% | +4.37% | 2.66x | 7.0 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.07751 | 75.834 | 72.719 | +7.27% | +1.94% | 0.34x | 15.5 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | RE/USD | 0.21743 | 64.656 | 64.769 | +9.56% | +0.41% | 0.79x | 27.6 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01661 | 62.590 | 54.654 | +5.93% | -0.42% | 2.00x | 36.1 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04865 | 59.200 | 54.736 | +3.84% | +2.74% | 0.08x | 16.5 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | ZEREBRO/USD | 0.02118 | 40.871 | 41.086 | +2.82% | +0.00% | 0.98x | 18.9 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.07136 | 37.029 | 46.419 | +3.86% | -0.54% | 0.33x | 23.9 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 1.18 | 35.049 | 39.813 | +1.58% | -0.56% | 0.81x | 5.9 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.6365 | 30.569 | 38.122 | +0.92% | -0.23% | 0.36x | 1.6 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.615e-06 | 27.679 | 33.663 | +0.72% | -0.22% | 0.51x | 8.3 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | XTZ/USD | 0.2225 | 22.708 | 28.609 | +0.51% | -0.38% | 0.60x | 12.1 | 2026-11-30T15:29:33.516472+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 72.719 | 0.07751 | +1.94% | 0.34x |
| 2 | SPACE/USD | 69.411 | 0.005726 | +4.37% | 2.66x |
| 3 | RE/USD | 64.769 | 0.21743 | +0.41% | 0.79x |
| 4 | SKY/USD | 54.736 | 0.04865 | +2.74% | 0.08x |
| 5 | 2Z/USD | 54.654 | 0.01661 | -0.42% | 2.00x |
| 6 | SYRUP/USD | 46.419 | 0.07136 | -0.54% | 0.33x |
| 7 | ZEREBRO/USD | 41.086 | 0.02118 | +0.00% | 0.98x |
| 8 | ATOM/USD | 39.813 | 1.18 | -0.56% | 0.81x |
| 9 | DOT/USD | 38.122 | 0.6365 | -0.23% | 0.36x |
| 10 | SHIB/USD | 33.663 | 3.615e-06 | -0.22% | 0.51x |
| 11 | XTZ/USD | 28.609 | 0.2225 | -0.38% | 0.60x |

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

- Persisted scans: 2461; predictions: 21874; observations: 1491158.
- Matured sampled outcomes across 1/6/24/48h: 56631; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 188 (sampled only; not a success-rate estimate).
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

**Writer:** 46449968167 · **Generation:** 2461 · **Legacy run:** 46449968167
**Main quote time:** 2026-11-30T15:29:40.140773+00:00 · **Legacy report time:** 2026-11-30T15:30:45.883708+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005726 | 106.27 | +4.37% | 2.66x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | USELESS/USD | 0.07751 | 75.83 | +1.94% | 0.34x | MODERATE 63/100 | VERY_HIGH 81/100 | Watch |
| 3 | RE/USD ⭐ | 0.21743 | 64.66 | +0.41% | 0.79x | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |
| 4 | 2Z/USD | 0.01661 | 62.59 | -0.42% | 2.00x | MODERATE 46/100 | EXTREME 85/100 | Do nothing |
| 5 | SKY/USD | 0.04865 | 59.20 | +2.74% | 0.08x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 6 | ZEREBRO/USD | 0.02118 | 40.87 | +0.00% | 0.98x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 7 | SYRUP/USD | 0.07136 | 37.03 | -0.54% | 0.33x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 8 | ATOM/USD | 1.18 | 35.05 | -0.56% | 0.81x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | DOT/USD | 0.6365 | 30.57 | -0.23% | 0.36x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SHIB/USD | 3.615e-06 | 27.68 | -0.22% | 0.51x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | XTZ/USD | 0.2225 | 22.71 | -0.38% | 0.60x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005685 | 85.00 | +1.88% | 3.99x | 4978 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | RE/USD ⭐ | 0.21743 | 73.15 | +0.25% | 1.07x | 4686 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SPACE/USD, RE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T15:15:34.110904+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46447045852
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6302fa8aeb59027fbb4cd66bf83295983a40419b (atomic ledger/results publication)
**Ledger generation:** 2460 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RE/USD | 0.21689 | 59.938 | 64.679 | +9.29% | -0.09% | 0.57x | 27.7 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 2 | SPACE/USD | 0.005546 | 56.867 | 44.209 | +2.48% | +2.90% | 0.81x | 10.8 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.07731 | 53.381 | 66.848 | +6.99% | -1.40% | 0.35x | 27.3 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 22/100 | EXTREME 97/100 | Do nothing | WATCH |
| 4 | SYRUP/USD | 0.07175 | 49.392 | 54.646 | +4.42% | -1.47% | 1.21x | 15.4 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 30/100 | EXTREME 90/100 | Do nothing | WATCH |
| 5 | XDG/USD | 0.0577926 | 47.926 | 54.696 | +0.62% | +0.11% | 0.27x | 3.9 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | 2Z/USD | 0.01683 | 45.750 | 61.238 | +7.33% | -2.21% | 0.56x | 29.9 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 18/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | SKY/USD | 0.04793 | 40.724 | 48.916 | +2.31% | +0.19% | 0.09x | 6.3 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | ATOM/USD | 1.185 | 39.940 | 38.193 | +2.01% | +0.19% | 1.08x | 15.2 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | DRV/USD | 0.37857 | 37.230 | 40.248 | +2.01% | -0.70% | 1.05x | 18.2 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | FUN/USD | 0.01132 | 37.083 | 25.716 | +0.27% | -0.61% | 2.44x | 17.6 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.09 | 34.835 | 36.013 | +0.52% | -0.21% | 0.99x | 6.5 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.6386 | 34.486 | 38.901 | +1.25% | -0.22% | 0.67x | 4.7 | 2026-11-30T15:15:25.454100+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 66.848 | 0.07731 | -1.40% | 0.35x |
| 2 | RE/USD | 64.679 | 0.21689 | -0.09% | 0.57x |
| 3 | 2Z/USD | 61.238 | 0.01683 | -2.21% | 0.56x |
| 4 | XDG/USD | 54.696 | 0.0577926 | +0.11% | 0.27x |
| 5 | SYRUP/USD | 54.646 | 0.07175 | -1.47% | 1.21x |
| 6 | SKY/USD | 48.916 | 0.04793 | +0.19% | 0.09x |
| 7 | SPACE/USD | 44.209 | 0.005546 | +2.90% | 0.81x |
| 8 | DRV/USD | 40.248 | 0.37857 | -0.70% | 1.05x |
| 9 | DOT/USD | 38.901 | 0.6386 | -0.22% | 0.67x |
| 10 | ATOM/USD | 38.193 | 1.185 | +0.19% | 1.08x |
| 11 | AAVE/USD | 36.013 | 92.09 | -0.21% | 0.99x |
| 12 | FUN/USD | 25.716 | 0.01132 | -0.61% | 2.44x |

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

- Persisted scans: 2460; predictions: 21863; observations: 1490548.
- Matured sampled outcomes across 1/6/24/48h: 56572; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 188 (sampled only; not a success-rate estimate).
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

**Writer:** 46447045852 · **Generation:** 2460 · **Legacy run:** 46447045852
**Main quote time:** 2026-11-30T15:15:34.110904+00:00 · **Legacy report time:** 2026-11-30T15:16:40.501182+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RE/USD | 0.21689 | 59.94 | -0.09% | 0.57x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 2 | SPACE/USD | 0.005546 | 56.87 | +2.90% | 0.81x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 3 | USELESS/USD | 0.07731 | 53.38 | -1.40% | 0.35x | WEAK 22/100 | EXTREME 97/100 | Do nothing |
| 4 | SYRUP/USD | 0.07175 | 49.39 | -1.47% | 1.21x | WEAK 30/100 | EXTREME 90/100 | Do nothing |
| 5 | XDG/USD | 0.0577926 | 47.93 | +0.11% | 0.27x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 6 | 2Z/USD | 0.01683 | 45.75 | -2.21% | 0.56x | WEAK 18/100 | EXTREME 100/100 | Do nothing |
| 7 | SKY/USD | 0.04793 | 40.72 | +0.19% | 0.09x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |
| 8 | ATOM/USD ⭐ | 1.185 | 39.94 | +0.19% | 1.08x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 9 | DRV/USD | 0.37857 | 37.23 | -0.70% | 1.05x | WEAK 24/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | FUN/USD | 0.01132 | 37.08 | -0.61% | 2.44x | WEAK 44/100 | VERY_HIGH 72/100 | Watch |
| 11 | AAVE/USD | 92.09 | 34.83 | -0.21% | 0.99x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | DOT/USD | 0.6386 | 34.49 | -0.22% | 0.67x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ATOM/USD ⭐ | 1.184 | 46.93 | +0.19% | 1.08x | 2627 | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

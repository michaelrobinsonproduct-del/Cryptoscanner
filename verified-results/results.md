# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T12:44:36.732269+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46420747047
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a37941f4dbcfd2c3ca32cc4165bd03138108c85c (atomic ledger/results publication)
**Ledger generation:** 2445 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07963 | 81.259 | 70.889 | +10.20% | +0.38% | 1.85x | 18.9 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04932 | 80.526 | 65.830 | +5.27% | -0.06% | 4.08x | 10.2 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9703 | 71.957 | 56.145 | +0.55% | +0.16% | 4.05x | 5.4 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07253 | 71.638 | 61.114 | +5.56% | +0.10% | 2.00x | 17.9 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ZEC/USD | 764 | 67.977 | 64.133 | +1.81% | +0.78% | 0.99x | 7.1 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0580495 | 57.698 | 61.315 | +1.07% | +0.25% | 0.51x | 2.3 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.122736 | 52.244 | 48.301 | +0.59% | +0.13% | 1.33x | 3.1 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AAVE/USD | 92.39 | 51.202 | 38.589 | +0.85% | +0.23% | 2.15x | 6.5 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 9 | DRV/USD | 0.37509 | 48.880 | 35.948 | +1.07% | -0.41% | 3.55x | 12.5 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.496e-06 | 40.503 | 44.668 | +0.72% | +0.43% | 0.37x | 5.7 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.6394 | 39.862 | 40.727 | +1.38% | -0.13% | 0.98x | 3.1 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07481 | 33.082 | 35.141 | +0.62% | +0.39% | 0.60x | 8.0 | 2026-11-30T12:44:28.235637+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 70.889 | 0.07963 | +0.38% | 1.85x |
| 2 | SKY/USD | 65.830 | 0.04932 | -0.06% | 4.08x |
| 3 | ZEC/USD | 64.133 | 764 | +0.78% | 0.99x |
| 4 | XDG/USD | 61.315 | 0.0580495 | +0.25% | 0.51x |
| 5 | SYRUP/USD | 61.114 | 0.07253 | +0.10% | 2.00x |
| 6 | NEAR/USD | 56.145 | 2.9703 | +0.16% | 4.05x |
| 7 | XLM/USD | 48.301 | 0.122736 | +0.13% | 1.33x |
| 8 | PEPE/USD | 44.668 | 3.496e-06 | +0.43% | 0.37x |
| 9 | DOT/USD | 40.727 | 0.6394 | -0.13% | 0.98x |
| 10 | AAVE/USD | 38.589 | 92.39 | +0.23% | 2.15x |
| 11 | DRV/USD | 35.948 | 0.37509 | -0.41% | 3.55x |
| 12 | CC/USD | 35.141 | 0.07481 | +0.39% | 0.60x |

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

- Persisted scans: 2445; predictions: 21683; observations: 1481411.
- Matured sampled outcomes across 1/6/24/48h: 56000; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46420747047 · **Generation:** 2445 · **Legacy run:** 46420747047
**Main quote time:** 2026-11-30T12:44:36.732269+00:00 · **Legacy report time:** 2026-11-30T12:45:35.052648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.07963 | 81.26 | +0.38% | 1.85x | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04932 | 80.53 | -0.06% | 4.08x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.9703 | 71.96 | +0.16% | 4.05x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | SYRUP/USD | 0.07253 | 71.64 | +0.10% | 2.00x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 5 | ZEC/USD | 764 | 67.98 | +0.78% | 0.99x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | XDG/USD | 0.0580495 | 57.70 | +0.25% | 0.51x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD ⭐ | 0.122736 | 52.24 | +0.13% | 1.33x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | AAVE/USD | 92.39 | 51.20 | +0.23% | 2.15x | STRONG 81/100 | HIGH 60/100 | Watch |
| 9 | DRV/USD | 0.37509 | 48.88 | -0.41% | 3.55x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 10 | PEPE/USD | 3.496e-06 | 40.50 | +0.43% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.6394 | 39.86 | -0.13% | 0.98x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | CC/USD | 0.07481 | 33.08 | +0.39% | 0.60x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04915 | 84.14 | +0.33% | 4.51x | 4544 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9687 | 58.95 | +0.14% | 4.52x | 12137 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD ⭐ | 0.122775 | 51.35 | +0.29% | 1.08x | 8075 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SKY/USD, NEAR/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

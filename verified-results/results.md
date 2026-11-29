# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T18:58:38.017809+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46297866009
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 549d128dd1d1e769372db962108823b184d4ca7d (atomic ledger/results publication)
**Ledger generation:** 2340 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZRO/USD | 1.143 | 91.416 | 72.473 | +7.83% | +0.79% | 8.15x | 17.5 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002713 | 90.209 | 74.470 | +6.85% | +0.15% | 3.03x | 11.1 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.524e-06 | 89.943 | 73.238 | +4.38% | +0.34% | 3.50x | 5.7 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 749.48 | 86.468 | 84.374 | +4.21% | -0.48% | 1.45x | 0.1 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 66.06 | 86.309 | 91.520 | +5.33% | -0.23% | 0.59x | 1.5 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 60552.3 | 83.929 | 69.495 | +2.07% | -0.11% | 3.67x | 0.0 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 72.49 | 80.331 | 74.273 | +2.85% | +0.15% | 1.53x | 1.4 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0582106 | 79.853 | 68.289 | +2.65% | -0.04% | 2.18x | 0.2 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.05481 | 78.300 | 82.666 | +4.08% | +0.02% | 0.55x | 1.8 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 187.4033 | 70.000 | 72.285 | +3.08% | +0.32% | 0.61x | 7.3 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.06981 | 65.399 | 66.889 | +6.69% | +0.43% | 0.64x | 18.7 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1669.72 | 62.043 | 65.032 | +1.44% | +0.12% | 0.64x | 0.1 | 2026-11-29T18:58:30.964714+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 91.520 | 66.06 | -0.23% | 0.59x |
| 2 | ZEC/USD | 84.374 | 749.48 | -0.48% | 1.45x |
| 3 | NIGHT/USD | 82.666 | 0.05481 | +0.02% | 0.55x |
| 4 | PUMP/USD | 74.470 | 0.002713 | +0.15% | 3.03x |
| 5 | SOL/USD | 74.273 | 72.49 | +0.15% | 1.53x |
| 6 | PEPE/USD | 73.238 | 3.524e-06 | +0.34% | 3.50x |
| 7 | ZRO/USD | 72.473 | 1.143 | +0.79% | 8.15x |
| 8 | TAO/USD | 72.285 | 187.4033 | +0.32% | 0.61x |
| 9 | XBT/USD | 69.495 | 60552.3 | -0.11% | 3.67x |
| 10 | XDG/USD | 68.289 | 0.0582106 | -0.04% | 2.18x |
| 11 | SYRUP/USD | 66.889 | 0.06981 | +0.43% | 0.64x |
| 12 | ETH/USD | 65.032 | 1669.72 | +0.12% | 0.64x |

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

- Persisted scans: 2340; predictions: 20493; observations: 1417474.
- Matured sampled outcomes across 1/6/24/48h: 51975; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 169 (sampled only; not a success-rate estimate).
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

**Writer:** 46297866009 · **Generation:** 2340 · **Legacy run:** 46297866009
**Main quote time:** 2026-11-29T18:58:38.017809+00:00 · **Legacy report time:** 2026-11-29T18:59:17.036865+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZRO/USD | 1.143 | 91.42 | +0.79% | 8.15x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002713 | 90.21 | +0.15% | 3.03x | STRONG 95/100 | HIGH 66/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.524e-06 | 89.94 | +0.34% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 749.48 | 86.47 | -0.48% | 1.45x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 66.06 | 86.31 | -0.23% | 0.59x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 60552.3 | 83.93 | -0.11% | 3.67x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD ⭐ | 72.49 | 80.33 | +0.15% | 1.53x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0582106 | 79.85 | -0.04% | 2.18x | STRONG 70/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD | 0.05481 | 78.30 | +0.02% | 0.55x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 187.4033 | 70.00 | +0.32% | 0.61x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | SYRUP/USD | 0.06981 | 65.40 | +0.43% | 0.64x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 12 | ETH/USD | 1669.72 | 62.04 | +0.12% | 0.64x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.526e-06 | 97.59 | +0.34% | 3.50x | 6802 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002706 | 89.06 | +0.15% | 3.03x | 3127 | STRONG 100/100 | HIGH 60/100 | Watch |
| 3 | SOL/USD ⭐ | 72.49 | 86.04 | +0.15% | 1.53x | 36168 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | LIGHTER/USD | 2.883 | 80.24 | +1.16% | 2.74x | 2343 | STRONG 90/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, PEPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

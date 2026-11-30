# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T12:54:19.344700+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46422345278
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9956055564b1b3e20d7413bb371d9c1c268141be (atomic ledger/results publication)
**Ledger generation:** 2446 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.0166 | 86.923 | 69.124 | +5.87% | +0.73% | 2.41x | 6.0 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | STRONG 98/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9979 | 80.461 | 63.878 | +1.48% | +0.32% | 4.72x | 3.0 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SKY/USD | 0.0491 | 77.629 | 63.544 | +4.80% | -0.18% | 4.10x | 8.1 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ZEC/USD | 772.61 | 69.653 | 73.887 | +2.96% | +0.18% | 0.48x | 3.6 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.0728 | 63.922 | 64.584 | +5.95% | +0.91% | 0.48x | 16.5 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.94299 | 61.259 | 58.276 | +0.56% | +0.24% | 1.18x | 1.3 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0583615 | 61.243 | 64.653 | +1.61% | +0.19% | 0.56x | 3.2 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XLM/USD | 0.12341 | 55.389 | 53.767 | +1.14% | +0.18% | 1.07x | 0.2 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1663.31 | 55.167 | 58.680 | +0.53% | +0.13% | 0.58x | 0.1 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 71.57 | 54.526 | 56.755 | +0.35% | +0.10% | 0.73x | 1.4 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | UNI/USD | 4.6735 | 52.622 | 37.148 | +0.54% | +0.09% | 9.83x | 5.6 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AVAX/USD | 6.438 | 49.012 | 43.812 | +0.81% | +0.05% | 1.50x | 4.7 | 2026-11-30T12:54:10.332615+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 73.887 | 772.61 | +0.18% | 0.48x |
| 2 | 2Z/USD | 69.124 | 0.0166 | +0.73% | 2.41x |
| 3 | XDG/USD | 64.653 | 0.0583615 | +0.19% | 0.56x |
| 4 | SYRUP/USD | 64.584 | 0.0728 | +0.91% | 0.48x |
| 5 | NEAR/USD | 63.878 | 2.9979 | +0.32% | 4.72x |
| 6 | SKY/USD | 63.544 | 0.0491 | -0.18% | 4.10x |
| 7 | ETH/USD | 58.680 | 1663.31 | +0.13% | 0.58x |
| 8 | XRP/USD | 58.276 | 0.94299 | +0.24% | 1.18x |
| 9 | SOL/USD | 56.755 | 71.57 | +0.10% | 0.73x |
| 10 | XLM/USD | 53.767 | 0.12341 | +0.18% | 1.07x |
| 11 | AVAX/USD | 43.812 | 6.438 | +0.05% | 1.50x |
| 12 | UNI/USD | 37.148 | 4.6735 | +0.09% | 9.83x |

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

- Persisted scans: 2446; predictions: 21695; observations: 1482020.
- Matured sampled outcomes across 1/6/24/48h: 56022; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46422345278 · **Generation:** 2446 · **Legacy run:** 46422345278
**Main quote time:** 2026-11-30T12:54:19.344700+00:00 · **Legacy report time:** 2026-11-30T12:55:11.555502+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD ⭐ | 0.0166 | 86.92 | +0.73% | 2.41x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | NEAR/USD | 2.9979 | 80.46 | +0.32% | 4.72x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD | 0.0491 | 77.63 | -0.18% | 4.10x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD | 772.61 | 69.65 | +0.18% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | SYRUP/USD | 0.0728 | 63.92 | +0.91% | 0.48x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 6 | XRP/USD ⭐ | 0.94299 | 61.26 | +0.24% | 1.18x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0583615 | 61.24 | +0.19% | 0.56x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XLM/USD ⭐ | 0.12341 | 55.39 | +0.18% | 1.07x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1663.31 | 55.17 | +0.13% | 0.58x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 71.57 | 54.53 | +0.10% | 0.73x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | UNI/USD | 4.6735 | 52.62 | +0.09% | 9.83x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | AVAX/USD | 6.438 | 49.01 | +0.05% | 1.50x | MODERATE 60/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.08097 | 79.32 | +2.51% | 1.01x | 2460 | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 2 | 2Z/USD ⭐ | 0.0166 | 74.48 | +1.53% | 2.32x | 1562 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.94331 | 65.38 | +0.72% | 2.08x | 20184 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.123409 | 63.69 | +0.69% | 1.38x | 8103 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** 2Z/USD, XRP/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

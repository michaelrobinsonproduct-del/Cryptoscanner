# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T18:06:52.869371+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47682973240
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d2b0a33840a6a4b3de108a769b76ac8384de4148 (atomic ledger/results publication)
**Ledger generation:** 3278 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46509.6 | 115.992 | 99.989 | +8.09% | +0.44% | 2.38x | 0.0 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0492302 | 107.990 | 99.350 | +10.65% | +0.73% | 1.50x | 1.3 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1443.97 | 97.387 | 99.965 | +8.74% | +0.36% | 0.56x | 0.1 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.98 | 97.282 | 99.193 | +9.60% | +0.29% | 0.66x | 1.6 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | INJ/USD | 5.427 | 96.019 | 96.314 | +11.23% | -0.11% | 1.03x | 7.4 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ADA/USD | 0.12933 | 95.260 | 94.584 | +5.96% | +0.25% | 0.94x | 4.3 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 156.3641 | 93.128 | 97.115 | +8.49% | +0.23% | 0.49x | 5.8 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5937 | 91.093 | 94.118 | +5.83% | +0.32% | 0.54x | 3.4 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0187 | 90.407 | 94.939 | +7.31% | +0.17% | 0.46x | 5.2 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AAVE/USD | 83.41 | 88.552 | 89.120 | +9.36% | +0.07% | 0.91x | 1.2 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 61.75 | 88.450 | 89.375 | +5.14% | +0.70% | 0.56x | 3.2 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77404 | 87.778 | 89.713 | +5.01% | +0.18% | 0.72x | 0.8 | 2026-12-06T18:06:46.348714+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46509.6 | +0.44% | 2.38x |
| 2 | ETH/USD | 99.965 | 1443.97 | +0.36% | 0.56x |
| 3 | XDG/USD | 99.350 | 0.0492302 | +0.73% | 1.50x |
| 4 | SOL/USD | 99.193 | 61.98 | +0.29% | 0.66x |
| 5 | TAO/USD | 97.115 | 156.3641 | +0.23% | 0.49x |
| 6 | INJ/USD | 96.314 | 5.427 | -0.11% | 1.03x |
| 7 | UNI/USD | 94.939 | 4.0187 | +0.17% | 0.46x |
| 8 | ADA/USD | 94.584 | 0.12933 | +0.25% | 0.94x |
| 9 | SUI/USD | 94.118 | 0.5937 | +0.32% | 0.54x |
| 10 | XRP/USD | 89.713 | 0.77404 | +0.18% | 0.72x |
| 11 | HYPE/USD | 89.375 | 61.75 | +0.70% | 0.56x |
| 12 | AAVE/USD | 89.120 | 83.41 | +0.07% | 0.91x |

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

- Persisted scans: 3278; predictions: 30297; observations: 1988092.
- Matured sampled outcomes across 1/6/24/48h: 85155; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 569 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47682973240 · **Generation:** 3278 · **Legacy run:** 47682973240
**Main quote time:** 2026-12-06T18:06:52.869371+00:00 · **Legacy report time:** 2026-12-06T18:07:22.529945+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46509.6 | 115.99 | +0.44% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0492302 | 107.99 | +0.73% | 1.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1443.97 | 97.39 | +0.36% | 0.56x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 61.98 | 97.28 | +0.29% | 0.66x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 5 | INJ/USD | 5.427 | 96.02 | -0.11% | 1.03x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 6 | ADA/USD | 0.12933 | 95.26 | +0.25% | 0.94x | STRONG 78/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 156.3641 | 93.13 | +0.23% | 0.49x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5937 | 91.09 | +0.32% | 0.54x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 4.0187 | 90.41 | +0.17% | 0.46x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | AAVE/USD | 83.41 | 88.55 | +0.07% | 0.91x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD | 61.75 | 88.45 | +0.70% | 0.56x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.77404 | 87.78 | +0.18% | 0.72x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46543 | 100.00 | +0.44% | 2.38x | 209167 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0493431 | 96.44 | +0.73% | 1.50x | 17718 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.972 | 93.59 | +0.97% | 2.04x | 25825 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | QNT/USD | 117.63 | 91.40 | +0.51% | 2.07x | 9975 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T11:47:24.799815+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47645416894
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c3917c5a7103de47c7e30c872e4f71cc02ca4d04 (atomic ledger/results publication)
**Ledger generation:** 3239 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.253e-06 | 111.601 | 94.189 | +8.22% | +0.59% | 2.45x | 3.1 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 152.0635 | 96.793 | 92.770 | +5.51% | -0.04% | 1.42x | 1.5 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 5.31 | 96.476 | 97.174 | +8.83% | +0.09% | 0.88x | 5.7 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1405.85 | 96.344 | 96.061 | +5.87% | +0.09% | 0.98x | 0.1 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 60.13 | 93.771 | 98.483 | +6.33% | +0.10% | 0.48x | 1.7 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BCH/USD | 173.45 | 89.818 | 89.820 | +9.88% | +0.44% | 0.78x | 5.2 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0468867 | 88.213 | 91.202 | +5.39% | +0.28% | 0.56x | 3.0 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 45082.8 | 87.077 | 88.421 | +4.78% | +0.13% | 0.80x | 0.0 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.91 | 86.005 | 92.095 | +5.41% | +0.08% | 0.35x | 1.6 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 3.9068 | 84.593 | 81.952 | +4.33% | -0.13% | 1.33x | 6.7 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AAVE/USD | 82.08 | 82.361 | 85.725 | +7.62% | -0.16% | 0.74x | 8.5 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.9341 | 76.497 | 80.710 | +4.16% | -0.03% | 0.60x | 6.8 | 2026-12-06T11:47:16.800114+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 98.483 | 60.13 | +0.10% | 0.48x |
| 2 | INJ/USD | 97.174 | 5.31 | +0.09% | 0.88x |
| 3 | ETH/USD | 96.061 | 1405.85 | +0.09% | 0.98x |
| 4 | PEPE/USD | 94.189 | 3.253e-06 | +0.59% | 2.45x |
| 5 | TAO/USD | 92.770 | 152.0635 | -0.04% | 1.42x |
| 6 | HYPE/USD | 92.095 | 61.91 | +0.08% | 0.35x |
| 7 | XDG/USD | 91.202 | 0.0468867 | +0.28% | 0.56x |
| 8 | BCH/USD | 89.820 | 173.45 | +0.44% | 0.78x |
| 9 | XBT/USD | 88.421 | 45082.8 | +0.13% | 0.80x |
| 10 | AAVE/USD | 85.725 | 82.08 | -0.16% | 0.74x |
| 11 | UNI/USD | 81.952 | 3.9068 | -0.13% | 1.33x |
| 12 | NEAR/USD | 80.710 | 2.9341 | -0.03% | 0.60x |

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

- Persisted scans: 3239; predictions: 29829; observations: 1964419.
- Matured sampled outcomes across 1/6/24/48h: 83676; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 523 (sampled only; not a success-rate estimate).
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

**Writer:** 47645416894 · **Generation:** 3239 · **Legacy run:** 47645416894
**Main quote time:** 2026-12-06T11:47:24.799815+00:00 · **Legacy report time:** 2026-12-06T11:48:01.537109+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.253e-06 | 111.60 | +0.59% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 152.0635 | 96.79 | -0.04% | 1.42x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 5.31 | 96.48 | +0.09% | 0.88x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1405.85 | 96.34 | +0.09% | 0.98x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 60.13 | 93.77 | +0.10% | 0.48x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | BCH/USD | 173.45 | 89.82 | +0.44% | 0.78x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0468867 | 88.21 | +0.28% | 0.56x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 45082.8 | 87.08 | +0.13% | 0.80x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 61.91 | 86.01 | +0.08% | 0.35x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 3.9068 | 84.59 | -0.13% | 1.33x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 11 | AAVE/USD | 82.08 | 82.36 | -0.16% | 0.74x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 12 | NEAR/USD | 2.9341 | 76.50 | -0.03% | 0.60x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 116.18 | 93.76 | +0.61% | 5.45x | 11546 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002321 | 92.99 | +1.13% | 3.02x | 5059 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BNB/USD | 444.09 | 92.66 | +0.12% | 1.43x | 11529 | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.252e-06 | 89.99 | +0.59% | 2.45x | 10253 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ARB/USD | 0.1139 | 88.06 | +1.06% | 1.75x | 5633 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

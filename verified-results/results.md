# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T11:56:45.847969+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47646299725
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c0e87c0e0fb5b14361df86e0c2e986e37988f601 (atomic ledger/results publication)
**Ledger generation:** 3240 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.25e-06 | 110.360 | 93.861 | +8.12% | +0.62% | 2.34x | 3.1 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.72 | 102.483 | 89.016 | +5.09% | -0.31% | 2.92x | 3.2 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 5.276 | 98.252 | 98.104 | +8.14% | -0.19% | 1.11x | 3.8 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1403.72 | 93.763 | 92.978 | +5.71% | +0.14% | 1.01x | 4.0 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 59.97 | 91.492 | 96.500 | +6.05% | +0.23% | 0.38x | 1.7 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BCH/USD | 173.45 | 87.385 | 88.252 | +9.88% | +0.13% | 0.85x | 8.1 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 151.7352 | 86.551 | 88.813 | +5.28% | -0.00% | 0.78x | 6.3 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0467845 | 84.400 | 90.019 | +5.16% | +0.31% | 0.28x | 2.1 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AAVE/USD | 81.89 | 83.940 | 86.152 | +7.37% | +0.23% | 0.66x | 7.3 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 44985.7 | 83.049 | 86.841 | +4.55% | +0.19% | 0.52x | 0.0 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ARB/USD | 0.1131 | 80.930 | 85.698 | +11.65% | -1.14% | 1.09x | 17.7 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8968 | 80.081 | 80.846 | +4.06% | -0.03% | 0.94x | 5.1 | 2026-12-06T11:56:36.964066+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 98.104 | 5.276 | -0.19% | 1.11x |
| 2 | SOL/USD | 96.500 | 59.97 | +0.23% | 0.38x |
| 3 | PEPE/USD | 93.861 | 3.25e-06 | +0.62% | 2.34x |
| 4 | ETH/USD | 92.978 | 1403.72 | +0.14% | 1.01x |
| 5 | XDG/USD | 90.019 | 0.0467845 | +0.31% | 0.28x |
| 6 | HYPE/USD | 89.016 | 61.72 | -0.31% | 2.92x |
| 7 | TAO/USD | 88.813 | 151.7352 | -0.00% | 0.78x |
| 8 | BCH/USD | 88.252 | 173.45 | +0.13% | 0.85x |
| 9 | XBT/USD | 86.841 | 44985.7 | +0.19% | 0.52x |
| 10 | AAVE/USD | 86.152 | 81.89 | +0.23% | 0.66x |
| 11 | ARB/USD | 85.698 | 0.1131 | -1.14% | 1.09x |
| 12 | UNI/USD | 80.846 | 3.8968 | -0.03% | 0.94x |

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

- Persisted scans: 3240; predictions: 29841; observations: 1965026.
- Matured sampled outcomes across 1/6/24/48h: 83712; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 523 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47646299725 · **Generation:** 3240 · **Legacy run:** 47646299725
**Main quote time:** 2026-12-06T11:56:45.847969+00:00 · **Legacy report time:** 2026-12-06T11:57:16.578279+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.25e-06 | 110.36 | +0.62% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 61.72 | 102.48 | -0.31% | 2.92x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 5.276 | 98.25 | -0.19% | 1.11x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD ⭐ | 1403.72 | 93.76 | +0.14% | 1.01x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 59.97 | 91.49 | +0.23% | 0.38x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | BCH/USD | 173.45 | 87.39 | +0.13% | 0.85x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 151.7352 | 86.55 | -0.00% | 0.78x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0467845 | 84.40 | +0.31% | 0.28x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 9 | AAVE/USD | 81.89 | 83.94 | +0.23% | 0.66x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 44985.7 | 83.05 | +0.19% | 0.52x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | ARB/USD | 0.1131 | 80.93 | -1.14% | 1.09x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 12 | UNI/USD | 3.8968 | 80.08 | -0.03% | 0.94x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1404.5 | 99.31 | +0.14% | 1.01x | 89534 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.253e-06 | 89.46 | +0.62% | 2.34x | 10222 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

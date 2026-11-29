# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T03:18:26.847990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46219451023
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9e09959a2cf946befc11cdc0386220f18b458734 (atomic ledger/results publication)
**Ledger generation:** 2244 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05668 | 114.485 | 95.580 | +7.63% | +0.78% | 10.09x | 8.8 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SYRUP/USD | 0.06776 | 66.278 | 47.185 | +3.56% | +0.82% | 5.97x | 17.7 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | LINK/USD | 9.09032 | 60.971 | 43.812 | +0.56% | +0.43% | 2.57x | 3.2 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FUN/USD | 0.01045 | 54.826 | 49.868 | +3.36% | +1.46% | 0.77x | 9.6 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ZEC/USD | 727.1 | 52.683 | 60.735 | +1.09% | +0.05% | 0.17x | 3.8 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.765 | 48.498 | 43.823 | +1.32% | +1.19% | 0.87x | 13.1 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04713 | 44.446 | 30.925 | +0.38% | -0.30% | 2.96x | 10.6 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.29093 | 41.024 | 41.859 | +1.63% | +0.73% | 0.55x | 11.0 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | SPX/USD | 0.2693 | 40.577 | 23.529 | +0.26% | +0.41% | 3.32x | 18.6 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | BCH/USD | 212.87 | 32.599 | 41.399 | +0.68% | +0.17% | 0.03x | 4.2 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | W/USD | 0.00871 | 23.267 | 27.839 | +0.35% | +0.35% | 0.37x | 11.5 | 2026-11-29T03:18:20.387781+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.580 | 0.05668 | +0.78% | 10.09x |
| 2 | ZEC/USD | 60.735 | 727.1 | +0.05% | 0.17x |
| 3 | FUN/USD | 49.868 | 0.01045 | +1.46% | 0.77x |
| 4 | SYRUP/USD | 47.185 | 0.06776 | +0.82% | 5.97x |
| 5 | TRUMP/USD | 43.823 | 0.765 | +1.19% | 0.87x |
| 6 | LINK/USD | 43.812 | 9.09032 | +0.43% | 2.57x |
| 7 | ONDO/USD | 41.859 | 0.29093 | +0.73% | 0.55x |
| 8 | BCH/USD | 41.399 | 212.87 | +0.17% | 0.03x |
| 9 | SKY/USD | 30.925 | 0.04713 | -0.30% | 2.96x |
| 10 | W/USD | 27.839 | 0.00871 | +0.35% | 0.37x |
| 11 | SPX/USD | 23.529 | 0.2693 | +0.41% | 3.32x |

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

- Persisted scans: 2244; predictions: 19723; observations: 1359020.
- Matured sampled outcomes across 1/6/24/48h: 48936; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46219451023 · **Generation:** 2244 · **Legacy run:** 46219451023
**Main quote time:** 2026-11-29T03:18:26.847990+00:00 · **Legacy report time:** 2026-11-29T03:19:27.886607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05668 | 114.48 | +0.78% | 10.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06776 | 66.28 | +0.82% | 5.97x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | LINK/USD ⭐ | 9.09032 | 60.97 | +0.43% | 2.57x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | FUN/USD | 0.01045 | 54.83 | +1.46% | 0.77x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 5 | ZEC/USD | 727.1 | 52.68 | +0.05% | 0.17x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | TRUMP/USD | 0.765 | 48.50 | +1.19% | 0.87x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | SKY/USD | 0.04713 | 44.45 | -0.30% | 2.96x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 8 | ONDO/USD | 0.29093 | 41.02 | +0.73% | 0.55x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 9 | SPX/USD | 0.2693 | 40.58 | +0.41% | 3.32x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 10 | BCH/USD | 212.87 | 32.60 | +0.17% | 0.03x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 11 | W/USD | 0.00871 | 23.27 | +0.35% | 0.37x | WEAK 37/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05651 | 100.00 | +0.78% | 10.09x | 19813 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06763 | 66.53 | +0.82% | 5.97x | 1806 | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 3 | LINK/USD ⭐ | 9.09969 | 53.05 | +0.43% | 2.57x | 4184 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | TEL/USD | 0.00233 | 46.31 | +0.17% | 3.12x | 2507 | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NIGHT/USD, SYRUP/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

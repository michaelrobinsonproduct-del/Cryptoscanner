# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T01:18:20.131073+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46210243126
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** dad35f85ed01537afe2868dee6e6eb14dc662149 (atomic ledger/results publication)
**Ledger generation:** 2232 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05361 | 70.109 | 64.451 | +1.80% | +0.39% | 1.37x | 3.7 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 722.72 | 66.836 | 56.182 | +0.49% | +0.39% | 1.87x | 4.4 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.408e-06 | 64.690 | 45.403 | +0.95% | +0.86% | 30.27x | 5.9 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 43.97 | 50.693 | 50.875 | +0.46% | +0.25% | 0.86x | 2.3 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04713 | 47.200 | 32.333 | +0.38% | +0.60% | 2.19x | 8.5 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.29129 | 45.316 | 44.236 | +1.76% | +1.68% | 0.27x | 6.9 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TON/USD | 0.96 | 38.944 | 30.358 | +0.52% | +0.10% | 1.81x | 10.4 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.06581 | 32.194 | 16.128 | +0.58% | +0.21% | 7.28x | 38.1 | 2026-11-29T01:18:14.613432+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 64.451 | 0.05361 | +0.39% | 1.37x |
| 2 | ZEC/USD | 56.182 | 722.72 | +0.39% | 1.87x |
| 3 | LTC/USD | 50.875 | 43.97 | +0.25% | 0.86x |
| 4 | PEPE/USD | 45.403 | 3.408e-06 | +0.86% | 30.27x |
| 5 | ONDO/USD | 44.236 | 0.29129 | +1.68% | 0.27x |
| 6 | SKY/USD | 32.333 | 0.04713 | +0.60% | 2.19x |
| 7 | TON/USD | 30.358 | 0.96 | +0.10% | 1.81x |
| 8 | SYRUP/USD | 16.128 | 0.06581 | +0.21% | 7.28x |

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

- Persisted scans: 2232; predictions: 19612; observations: 1351724.
- Matured sampled outcomes across 1/6/24/48h: 48514; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46210243126 · **Generation:** 2232 · **Legacy run:** 46210243126
**Main quote time:** 2026-11-29T01:18:20.131073+00:00 · **Legacy report time:** 2026-11-29T01:19:16.725157+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05361 | 70.11 | +0.39% | 1.37x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 722.72 | 66.84 | +0.39% | 1.87x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.408e-06 | 64.69 | +0.86% | 30.27x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 43.97 | 50.69 | +0.25% | 0.86x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04713 | 47.20 | +0.60% | 2.19x | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 6 | ONDO/USD | 0.29129 | 45.32 | +1.68% | 0.27x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 7 | TON/USD | 0.96 | 38.94 | +0.10% | 1.81x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 8 | SYRUP/USD ⭐ | 0.06581 | 32.19 | +0.21% | 7.28x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05363 | 60.98 | +0.39% | 1.37x | 17163 | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.406e-06 | 59.38 | +0.86% | 30.27x | 5109 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 722.98 | 59.03 | +0.39% | 1.87x | 15346 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 4 | SKY/USD ⭐ | 0.04713 | 35.48 | +0.60% | 2.19x | 5802 | STRONG 78/100 | HIGH 66/100 | Consider small entry |
| 5 | SYRUP/USD ⭐ | 0.06581 | 31.15 | +0.21% | 7.28x | 1786 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 6 | PEARL/USD | 1.7534 | 28.13 | +0.40% | 1.38x | 2637 | MODERATE 54/100 | HIGH 66/100 | Watch |

**Same-run overlap:** NIGHT/USD, ZEC/USD, PEPE/USD, SKY/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

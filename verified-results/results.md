# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T23:06:18.255309+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48425682242
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5511220f360c16a4e7e7d897f47eda8a44dd556a (atomic ledger/results publication)
**Ledger generation:** 3601 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.19 | 115.940 | 99.221 | +8.21% | +0.34% | 7.38x | 1.6 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50257.1 | 103.046 | 97.666 | +6.27% | -0.12% | 1.60x | 2.4 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 24.364 | 95.826 | 84.259 | +5.94% | +0.17% | 2.07x | 7.4 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 7.51714 | 93.201 | 77.999 | +3.46% | +0.04% | 11.66x | 2.4 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1505.1 | 92.349 | 92.565 | +5.37% | -0.18% | 1.07x | 0.1 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 62.06 | 84.984 | 82.110 | +3.99% | -0.26% | 1.42x | 1.6 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 92.47 | 84.030 | 79.081 | +4.47% | +0.28% | 1.35x | 4.3 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07642 | 79.323 | 80.029 | +8.63% | -3.14% | 13.82x | 17.0 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.092777 | 78.990 | 75.707 | +11.27% | +0.13% | 1.26x | 16.5 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZEC/USD | 775.53 | 75.363 | 58.156 | +0.75% | +0.44% | 2.68x | 4.3 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 35.69 | 69.451 | 68.418 | +2.15% | -0.28% | 1.24x | 2.8 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.81422 | 68.946 | 77.333 | +3.26% | -0.18% | 0.25x | 1.0 | 2026-12-09T23:06:11.655451+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.221 | 64.19 | +0.34% | 7.38x |
| 2 | XBT/USD | 97.666 | 50257.1 | -0.12% | 1.60x |
| 3 | ETH/USD | 92.565 | 1505.1 | -0.18% | 1.07x |
| 4 | VVV/USD | 84.259 | 24.364 | +0.17% | 2.07x |
| 5 | SOL/USD | 82.110 | 62.06 | -0.26% | 1.42x |
| 6 | TRUST/USD | 80.029 | 0.07642 | -3.14% | 13.82x |
| 7 | AAVE/USD | 79.081 | 92.47 | +0.28% | 1.35x |
| 8 | LINK/USD | 77.999 | 7.51714 | +0.04% | 11.66x |
| 9 | XRP/USD | 77.333 | 0.81422 | -0.18% | 0.25x |
| 10 | CAP/USD | 75.707 | 0.092777 | +0.13% | 1.26x |
| 11 | LTC/USD | 68.418 | 35.69 | -0.28% | 1.24x |
| 12 | ZEC/USD | 58.156 | 775.53 | +0.44% | 2.68x |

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

- Persisted scans: 3601; predictions: 33940; observations: 2181964.
- Matured sampled outcomes across 1/6/24/48h: 95246; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48425682242 · **Generation:** 3601 · **Legacy run:** 48425682242
**Main quote time:** 2026-12-09T23:06:18.255309+00:00 · **Legacy report time:** 2026-12-09T23:06:50.736521+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.19 | 115.94 | +0.34% | 7.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 50257.1 | 103.05 | -0.12% | 1.60x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD ⭐ | 24.364 | 95.83 | +0.17% | 2.07x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 7.51714 | 93.20 | +0.04% | 11.66x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1505.1 | 92.35 | -0.18% | 1.07x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 62.06 | 84.98 | -0.26% | 1.42x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD ⭐ | 92.47 | 84.03 | +0.28% | 1.35x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | TRUST/USD | 0.07642 | 79.32 | -3.14% | 13.82x | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing |
| 9 | CAP/USD ⭐ | 0.092777 | 78.99 | +0.13% | 1.26x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | ZEC/USD | 775.53 | 75.36 | +0.44% | 2.68x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | LTC/USD | 35.69 | 69.45 | -0.28% | 1.24x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.81422 | 68.95 | -0.18% | 0.25x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.23 | 100.00 | +0.34% | 7.38x | 18370 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 92.47 | 88.40 | +0.28% | 1.35x | 7205 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 24.364 | 84.61 | +0.17% | 2.07x | 8368 | STRONG 92/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD ⭐ | 0.092587 | 78.64 | +0.13% | 1.26x | 13828 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, VVV/USD, AAVE/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

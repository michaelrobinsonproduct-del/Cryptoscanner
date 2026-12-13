# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T13:36:06.839102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49115584773
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8c135d0fc2cdf11b16e5f26a640da9f0b6ce2711 (atomic ledger/results publication)
**Ledger generation:** 4009 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.13 | 79.819 | 75.088 | +3.10% | -0.07% | 1.51x | 3.3 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78318 | 63.741 | 59.830 | +0.77% | +0.02% | 1.38x | 1.1 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 720.94 | 61.137 | 60.565 | +0.97% | +0.10% | 1.01x | 2.5 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.86715 | 60.571 | 61.778 | +4.98% | +0.08% | 0.84x | 36.0 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.7285 | 59.367 | 68.229 | +10.78% | -0.30% | 0.26x | 19.7 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.5125 | 59.240 | 64.332 | +1.59% | +0.00% | 0.49x | 3.6 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1474.67 | 58.224 | 63.208 | +1.18% | +0.03% | 0.49x | 0.1 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.104 | 58.117 | 68.073 | +5.68% | -0.38% | 0.19x | 9.5 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.0387 | 56.641 | 38.913 | +0.39% | +0.55% | 4.13x | 2.6 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.21007 | 56.400 | 48.919 | +1.17% | +0.13% | 1.69x | 2.7 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9222 | 54.716 | 61.553 | +3.58% | +0.05% | 0.29x | 6.9 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.551 | 54.143 | 47.661 | +2.40% | +0.13% | 1.58x | 1.8 | 2026-12-13T13:36:00.883745+00:00 | Not calibrated | MODERATE 62/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.088 | 61.13 | -0.07% | 1.51x |
| 2 | PIEVERSE/USD | 68.229 | 4.7285 | -0.30% | 0.26x |
| 3 | LIGHTER/USD | 68.073 | 2.104 | -0.38% | 0.19x |
| 4 | NEAR/USD | 64.332 | 2.5125 | +0.00% | 0.49x |
| 5 | ETH/USD | 63.208 | 1474.67 | +0.03% | 0.49x |
| 6 | DGAI/USD | 61.778 | 0.86715 | +0.08% | 0.84x |
| 7 | UNI/USD | 61.553 | 3.9222 | +0.05% | 0.29x |
| 8 | ZEC/USD | 60.565 | 720.94 | +0.10% | 1.01x |
| 9 | XRP/USD | 59.830 | 0.78318 | +0.02% | 1.38x |
| 10 | LINK/USD | 48.919 | 7.21007 | +0.13% | 1.69x |
| 11 | DOT/USD | 47.661 | 0.551 | +0.13% | 1.58x |
| 12 | NIGHT/USD | 38.913 | 0.0387 | +0.55% | 4.13x |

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

- Persisted scans: 4009; predictions: 38336; observations: 2425774.
- Matured sampled outcomes across 1/6/24/48h: 112447; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 951 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49115584773 · **Generation:** 4009 · **Legacy run:** 49115584773
**Main quote time:** 2026-12-13T13:36:06.839102+00:00 · **Legacy report time:** 2026-12-13T13:37:01.505696+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.13 | 79.82 | -0.07% | 1.51x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.78318 | 63.74 | +0.02% | 1.38x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 720.94 | 61.14 | +0.10% | 1.01x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.86715 | 60.57 | +0.08% | 0.84x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 5 | PIEVERSE/USD | 4.7285 | 59.37 | -0.30% | 0.26x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 6 | NEAR/USD | 2.5125 | 59.24 | +0.00% | 0.49x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1474.67 | 58.22 | +0.03% | 0.49x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | LIGHTER/USD | 2.104 | 58.12 | -0.38% | 0.19x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | NIGHT/USD | 0.0387 | 56.64 | +0.55% | 4.13x | STRONG 83/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 7.21007 | 56.40 | +0.13% | 1.69x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 11 | UNI/USD | 3.9222 | 54.72 | +0.05% | 0.29x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD ⭐ | 0.551 | 54.14 | +0.13% | 1.58x | STRONG 72/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03863 | 74.06 | +0.21% | 3.94x | 3157 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5514 | 59.58 | +0.13% | 1.58x | 8867 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

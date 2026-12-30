# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:44:24.923536+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52647372607
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 731582be96b00fa97922915f60dd12fc32444504 (atomic ledger/results publication)
**Ledger generation:** 5873 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.5621 | 71.434 | 53.222 | +1.09% | +0.64% | 3.37x | 6.4 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.3457 | 71.063 | 72.132 | +2.90% | +0.75% | 0.52x | 6.4 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CC/USD | 0.09155 | 67.156 | 64.721 | +2.20% | +1.08% | 0.70x | 1.1 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003339 | 61.217 | 53.781 | +1.89% | +0.97% | 1.26x | 3.0 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 179.7891 | 59.579 | 61.802 | +1.50% | +1.02% | 0.27x | 7.4 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 399.85 | 58.225 | 47.283 | +0.94% | +0.40% | 1.89x | 7.8 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1541.47 | 57.638 | 57.373 | +0.34% | +0.07% | 0.99x | 0.1 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 36.075 | 56.792 | 57.716 | +1.18% | +0.61% | 0.60x | 11.1 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ZEC/USD | 867.29 | 51.044 | 55.830 | +0.28% | +0.45% | 0.30x | 2.3 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5514 | 50.717 | 52.032 | +0.55% | +0.07% | 0.83x | 3.6 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.04131 | 50.306 | 49.742 | +1.23% | +0.78% | 0.66x | 9.7 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 59.49 | 49.307 | 56.402 | +0.32% | +0.00% | 0.29x | 1.7 | 2026-12-30T00:44:19.921765+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 72.132 | 2.3457 | +0.75% | 0.52x |
| 2 | CC/USD | 64.721 | 0.09155 | +1.08% | 0.70x |
| 3 | TAO/USD | 61.802 | 179.7891 | +1.02% | 0.27x |
| 4 | VVV/USD | 57.716 | 36.075 | +0.61% | 0.60x |
| 5 | ETH/USD | 57.373 | 1541.47 | +0.07% | 0.99x |
| 6 | SOL/USD | 56.402 | 59.49 | +0.00% | 0.29x |
| 7 | ZEC/USD | 55.830 | 867.29 | +0.45% | 0.30x |
| 8 | PENGU/USD | 53.781 | 0.003339 | +0.97% | 1.26x |
| 9 | UNI/USD | 53.222 | 4.5621 | +0.64% | 3.37x |
| 10 | SUI/USD | 52.032 | 0.5514 | +0.07% | 0.83x |
| 11 | NIGHT/USD | 49.742 | 0.04131 | +0.78% | 0.66x |
| 12 | XMR/USD | 47.283 | 399.85 | +0.40% | 1.89x |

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

- Persisted scans: 5873; predictions: 56510; observations: 3546754.
- Matured sampled outcomes across 1/6/24/48h: 172211; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52647372607 · **Generation:** 5873 · **Legacy run:** 52647372607
**Main quote time:** 2026-12-30T00:44:24.923536+00:00 · **Legacy report time:** 2026-12-30T00:44:56.446174+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.5621 | 71.43 | +0.64% | 3.37x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.3457 | 71.06 | +0.75% | 0.52x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | CC/USD | 0.09155 | 67.16 | +1.08% | 0.70x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003339 | 61.22 | +0.97% | 1.26x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 179.7891 | 59.58 | +1.02% | 0.27x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 399.85 | 58.23 | +0.40% | 1.89x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1541.47 | 57.64 | +0.07% | 0.99x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 36.075 | 56.79 | +0.61% | 0.60x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | ZEC/USD | 867.29 | 51.04 | +0.45% | 0.30x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.5514 | 50.72 | +0.07% | 0.83x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 11 | NIGHT/USD | 0.04131 | 50.31 | +0.78% | 0.66x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 59.49 | 49.31 | +0.00% | 0.29x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003339 | 55.87 | +0.97% | 1.26x | 8021 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T15:01:07.993727+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50319493394
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1608572a3cd40bad0c1a69da67f22eb19f591b56 (atomic ledger/results publication)
**Ledger generation:** 4595 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VELO/USD | 0.001498 | 106.116 | 75.276 | +7.61% | +3.17% | 2.84x | 6.7 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MON/USD | 0.00838 | 94.889 | 82.276 | +5.14% | -0.48% | 3.67x | 11.9 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 3 | VVV/USD | 27.38 | 92.060 | 80.704 | +4.96% | -0.66% | 2.47x | 9.1 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.65582 | 82.005 | 69.302 | +2.77% | -0.46% | 51.19x | 6.7 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5707 | 81.552 | 69.176 | +2.28% | -0.52% | 9.47x | 3.5 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2774 | 80.296 | 69.724 | +2.13% | +0.31% | 1.90x | 0.4 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1463.71 | 79.410 | 66.126 | +1.97% | -0.34% | 3.75x | 5.3 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 63.81 | 70.745 | 68.775 | +2.08% | -0.84% | 1.62x | 1.6 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | QNT/USD | 118.33 | 70.596 | 54.581 | +2.56% | +0.20% | 53.59x | 7.6 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XDG/USD | 0.0462136 | 70.234 | 58.121 | +1.29% | -0.58% | 2.83x | 5.3 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TAO/USD | 159.5447 | 58.073 | 52.323 | +0.27% | -0.71% | 1.93x | 9.2 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SENT/USD | 0.027802 | 56.395 | 40.418 | +1.82% | +0.20% | 101.77x | 6.5 | 2026-12-18T15:01:00.062720+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.276 | 0.00838 | -0.48% | 3.67x |
| 2 | VVV/USD | 80.704 | 27.38 | -0.66% | 2.47x |
| 3 | VELO/USD | 75.276 | 0.001498 | +3.17% | 2.84x |
| 4 | NEAR/USD | 69.724 | 2.2774 | +0.31% | 1.90x |
| 5 | LINK/USD | 69.302 | 7.65582 | -0.46% | 51.19x |
| 6 | SUI/USD | 69.176 | 0.5707 | -0.52% | 9.47x |
| 7 | HYPE/USD | 68.775 | 63.81 | -0.84% | 1.62x |
| 8 | ETH/USD | 66.126 | 1463.71 | -0.34% | 3.75x |
| 9 | XDG/USD | 58.121 | 0.0462136 | -0.58% | 2.83x |
| 10 | QNT/USD | 54.581 | 118.33 | +0.20% | 53.59x |
| 11 | TAO/USD | 52.323 | 159.5447 | -0.71% | 1.93x |
| 12 | SENT/USD | 40.418 | 0.027802 | +0.20% | 101.77x |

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

- Persisted scans: 4595; predictions: 45004; observations: 2776930.
- Matured sampled outcomes across 1/6/24/48h: 134549; gap abstentions: 41507. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50319493394 · **Generation:** 4595 · **Legacy run:** 50319493394
**Main quote time:** 2026-12-18T15:01:07.993727+00:00 · **Legacy report time:** 2026-12-18T15:01:39.317858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VELO/USD ⭐ | 0.001498 | 106.12 | +3.17% | 2.84x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | MON/USD | 0.00838 | 94.89 | -0.48% | 3.67x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | VVV/USD | 27.38 | 92.06 | -0.66% | 2.47x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.65582 | 82.01 | -0.46% | 51.19x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5707 | 81.55 | -0.52% | 9.47x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2774 | 80.30 | +0.31% | 1.90x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1463.71 | 79.41 | -0.34% | 3.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 63.81 | 70.75 | -0.84% | 1.62x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | QNT/USD | 118.33 | 70.60 | +0.20% | 53.59x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 10 | XDG/USD | 0.0462136 | 70.23 | -0.58% | 2.83x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | TAO/USD | 159.5447 | 58.07 | -0.71% | 1.93x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 12 | SENT/USD | 0.027802 | 56.40 | +0.20% | 101.77x | STRONG 73/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VELO/USD ⭐ | 0.001498 | 87.52 | +3.17% | 2.84x | 7681 | STRONG 99/100 | VERY_HIGH 82/100 | Watch |
| 2 | RIVER/USD | 1.0689 | 80.48 | +2.87% | 1.39x | 3297 | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.277 | 74.91 | +0.31% | 1.90x | 15353 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VELO/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

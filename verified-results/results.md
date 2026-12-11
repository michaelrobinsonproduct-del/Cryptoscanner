# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:02:32.668315+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48684954370
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 93ac016b86ba32f4f3427ead61d5956e65f856d7 (atomic ledger/results publication)
**Ledger generation:** 3739 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 757.81 | 81.246 | 61.460 | +1.34% | +0.96% | 3.18x | 5.8 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04385 | 79.112 | 55.023 | +4.06% | +1.82% | 4.19x | 29.7 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.578 | 76.597 | 57.494 | +1.37% | +0.82% | 3.32x | 3.5 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.26 | 73.803 | 55.219 | +1.21% | +0.72% | 5.14x | 4.0 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1463.63 | 71.600 | 62.404 | +1.06% | +0.53% | 1.66x | 0.1 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NEAR/USD | 2.6552 | 70.773 | 63.656 | +1.40% | +1.06% | 1.18x | 2.3 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | AAVE/USD | 90.87 | 69.056 | 49.950 | +0.74% | +0.82% | 3.62x | 1.1 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7855 | 66.794 | 59.274 | +0.67% | +0.61% | 1.45x | 0.8 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 36.49 | 65.794 | 61.196 | +1.28% | +0.61% | 1.16x | 5.5 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 58.68 | 64.248 | 62.966 | +1.26% | +0.76% | 0.75x | 1.7 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 47355.6 | 62.106 | 61.651 | +1.02% | +0.52% | 0.78x | 1.0 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.11805 | 58.967 | 52.697 | +0.65% | +0.65% | 1.30x | 2.6 | 2026-12-11T01:02:25.515041+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 63.656 | 2.6552 | +1.06% | 1.18x |
| 2 | SOL/USD | 62.966 | 58.68 | +0.76% | 0.75x |
| 3 | ETH/USD | 62.404 | 1463.63 | +0.53% | 1.66x |
| 4 | XBT/USD | 61.651 | 47355.6 | +0.52% | 0.78x |
| 5 | ZEC/USD | 61.460 | 757.81 | +0.96% | 3.18x |
| 6 | LTC/USD | 61.196 | 36.49 | +0.61% | 1.16x |
| 7 | XRP/USD | 59.274 | 0.7855 | +0.61% | 1.45x |
| 8 | SUI/USD | 57.494 | 0.578 | +0.82% | 3.32x |
| 9 | LINK/USD | 55.219 | 7.26 | +0.72% | 5.14x |
| 10 | STRK/USD | 55.023 | 0.04385 | +1.82% | 4.19x |
| 11 | XLM/USD | 52.697 | 0.11805 | +0.65% | 1.30x |
| 12 | AAVE/USD | 49.950 | 90.87 | +0.82% | 3.62x |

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

- Persisted scans: 3739; predictions: 35130; observations: 2263816.
- Matured sampled outcomes across 1/6/24/48h: 99920; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 656 (sampled only; not a success-rate estimate).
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

**Writer:** 48684954370 · **Generation:** 3739 · **Legacy run:** 48684954370
**Main quote time:** 2026-12-11T01:02:32.668315+00:00 · **Legacy report time:** 2026-12-11T01:03:24.259489+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 757.81 | 81.25 | +0.96% | 3.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04385 | 79.11 | +1.82% | 4.19x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.578 | 76.60 | +0.82% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.26 | 73.80 | +0.72% | 5.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1463.63 | 71.60 | +0.53% | 1.66x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | NEAR/USD ⭐ | 2.6552 | 70.77 | +1.06% | 1.18x | STRONG 80/100 | HIGH 62/100 | Watch |
| 7 | AAVE/USD | 90.87 | 69.06 | +0.82% | 3.62x | STRONG 90/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD ⭐ | 0.7855 | 66.79 | +0.61% | 1.45x | STRONG 88/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD ⭐ | 36.49 | 65.79 | +0.61% | 1.16x | STRONG 78/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 58.68 | 64.25 | +0.76% | 0.75x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 47355.6 | 62.11 | +0.52% | 0.78x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.11805 | 58.97 | +0.65% | 1.30x | STRONG 74/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0438 | 89.59 | +1.82% | 4.19x | 7114 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 758.24 | 73.01 | +0.96% | 3.18x | 23818 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5786 | 70.02 | +0.82% | 3.32x | 4721 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1463.46 | 68.68 | +0.53% | 1.66x | 41896 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.6598 | 65.75 | +1.06% | 1.18x | 15515 | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78566 | 62.83 | +0.61% | 1.45x | 25572 | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD ⭐ | 7.2623 | 61.62 | +0.72% | 5.14x | 5612 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | LTC/USD ⭐ | 36.49 | 58.79 | +0.61% | 1.16x | 13791 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, STRK/USD, SUI/USD, LINK/USD, ETH/USD, NEAR/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

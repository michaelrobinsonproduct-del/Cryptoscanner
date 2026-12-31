# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T01:20:01.220402+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52876990716
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 21ae3bb988de59b30b7ff2da6746da060c8832da (atomic ledger/results publication)
**Ledger generation:** 6001 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003679 | 107.773 | 84.531 | +5.66% | +1.65% | 4.09x | 10.9 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1650.11 | 97.575 | 78.568 | +3.48% | +0.80% | 5.77x | 1.6 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5757 | 91.617 | 78.848 | +3.65% | +0.54% | 2.00x | 3.5 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 68.74 | 90.075 | 80.732 | +3.88% | +1.05% | 1.41x | 2.9 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.93604 | 88.252 | 79.340 | +3.99% | +0.83% | 1.48x | 7.1 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04686 | 87.649 | 65.691 | +3.79% | +1.39% | 3.61x | 2.1 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ZEC/USD | 1005.6 | 86.399 | 74.985 | +3.31% | -0.72% | 5.51x | 6.4 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.10083 | 85.189 | 77.197 | +3.60% | +1.62% | 0.99x | 5.9 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77547 | 84.818 | 72.451 | +2.50% | +0.85% | 1.81x | 0.1 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SOL/USD | 61.84 | 77.706 | 71.474 | +2.47% | +0.36% | 1.44x | 1.6 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XLM/USD | 0.111773 | 76.937 | 75.088 | +3.23% | +0.41% | 0.98x | 5.0 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 51469.1 | 76.796 | 76.315 | +3.05% | +0.82% | 0.64x | 0.0 | 2026-12-31T01:19:53.003708+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 84.531 | 0.003679 | +1.65% | 4.09x |
| 2 | HYPE/USD | 80.732 | 68.74 | +1.05% | 1.41x |
| 3 | LINK/USD | 79.340 | 7.93604 | +0.83% | 1.48x |
| 4 | SUI/USD | 78.848 | 0.5757 | +0.54% | 2.00x |
| 5 | ETH/USD | 78.568 | 1650.11 | +0.80% | 5.77x |
| 6 | CC/USD | 77.197 | 0.10083 | +1.62% | 0.99x |
| 7 | XBT/USD | 76.315 | 51469.1 | +0.82% | 0.64x |
| 8 | XLM/USD | 75.088 | 0.111773 | +0.41% | 0.98x |
| 9 | ZEC/USD | 74.985 | 1005.6 | -0.72% | 5.51x |
| 10 | XRP/USD | 72.451 | 0.77547 | +0.85% | 1.81x |
| 11 | SOL/USD | 71.474 | 61.84 | +0.36% | 1.44x |
| 12 | HBAR/USD | 65.691 | 0.04686 | +1.39% | 3.61x |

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

- Persisted scans: 6001; predictions: 58032; observations: 3624136.
- Matured sampled outcomes across 1/6/24/48h: 177616; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1180 (sampled only; not a success-rate estimate).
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

**Writer:** 52876990716 · **Generation:** 6001 · **Legacy run:** 52876990716
**Main quote time:** 2026-12-31T01:20:01.220402+00:00 · **Legacy report time:** 2026-12-31T01:20:36.861341+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003679 | 107.77 | +1.65% | 4.09x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1650.11 | 97.57 | +0.80% | 5.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD | 0.5757 | 91.62 | +0.54% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 68.74 | 90.07 | +1.05% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.93604 | 88.25 | +0.83% | 1.48x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD | 0.04686 | 87.65 | +1.39% | 3.61x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | ZEC/USD ⭐ | 1005.6 | 86.40 | -0.72% | 5.51x | STRONG 83/100 | HIGH 61/100 | Watch |
| 8 | CC/USD ⭐ | 0.10083 | 85.19 | +1.62% | 0.99x | STRONG 83/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.77547 | 84.82 | +0.85% | 1.81x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 10 | SOL/USD | 61.84 | 77.71 | +0.36% | 1.44x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | XLM/USD | 0.111773 | 76.94 | +0.41% | 0.98x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 51469.1 | 76.80 | +0.82% | 0.64x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1649.02 | 97.85 | +0.09% | 4.65x | 48443 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003682 | 92.47 | +0.74% | 3.14x | 6630 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 1004.28 | 89.81 | +0.16% | 6.58x | 51269 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 68.75 | 88.71 | +0.90% | 1.45x | 15436 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | CC/USD ⭐ | 0.10082 | 82.21 | +0.70% | 1.02x | 16052 | STRONG 86/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.131055 | 79.21 | +0.35% | 1.31x | 7938 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, ETH/USD, HYPE/USD, ZEC/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

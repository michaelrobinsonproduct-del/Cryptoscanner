# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T02:55:26.385476+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52889183983
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e3260290b036abd8520c0f9c91300dffa17e68ab (atomic ledger/results publication)
**Ledger generation:** 6009 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08218 | 126.526 | 94.517 | +11.67% | +3.54% | 2.43x | 11.0 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | CC/USD | 0.10402 | 114.328 | 96.153 | +6.87% | +1.07% | 2.28x | 7.7 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003835 | 100.902 | 89.631 | +7.97% | -0.23% | 2.24x | 5.2 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003724 | 89.823 | 90.525 | +6.95% | +0.16% | 0.85x | 10.7 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.12195 | 88.698 | 77.077 | +3.68% | +0.54% | 1.89x | 7.4 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LIGHTER/USD | 2.552 | 87.311 | 83.851 | +6.07% | +0.39% | 1.15x | 11.8 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.82 | 81.080 | 81.581 | +4.00% | +0.28% | 0.81x | 2.9 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1648.85 | 75.177 | 78.803 | +3.40% | +0.43% | 0.42x | 0.1 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0479553 | 73.366 | 68.608 | +1.96% | +0.40% | 1.28x | 0.1 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XLM/USD | 0.110821 | 72.073 | 71.395 | +2.35% | +0.36% | 0.89x | 0.1 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | DASH/USD | 35.595 | 71.163 | 80.284 | +4.03% | -0.80% | 0.49x | 5.9 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77051 | 70.753 | 67.602 | +1.85% | +0.34% | 1.15x | 0.6 | 2026-12-31T02:55:19.857532+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.153 | 0.10402 | +1.07% | 2.28x |
| 2 | STRK/USD | 94.517 | 0.08218 | +3.54% | 2.43x |
| 3 | PUMP/USD | 90.525 | 0.003724 | +0.16% | 0.85x |
| 4 | PENGU/USD | 89.631 | 0.003835 | -0.23% | 2.24x |
| 5 | LIGHTER/USD | 83.851 | 2.552 | +0.39% | 1.15x |
| 6 | HYPE/USD | 81.581 | 68.82 | +0.28% | 0.81x |
| 7 | DASH/USD | 80.284 | 35.595 | -0.80% | 0.49x |
| 8 | ETH/USD | 78.803 | 1648.85 | +0.43% | 0.42x |
| 9 | ALGO/USD | 77.077 | 0.12195 | +0.54% | 1.89x |
| 10 | XLM/USD | 71.395 | 0.110821 | +0.36% | 0.89x |
| 11 | XDG/USD | 68.608 | 0.0479553 | +0.40% | 1.28x |
| 12 | XRP/USD | 67.602 | 0.77051 | +0.34% | 1.15x |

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

- Persisted scans: 6009; predictions: 58128; observations: 3628976.
- Matured sampled outcomes across 1/6/24/48h: 177994; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1185 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52889183983 · **Generation:** 6009 · **Legacy run:** 52889183983
**Main quote time:** 2026-12-31T02:55:26.385476+00:00 · **Legacy report time:** 2026-12-31T02:56:09.190980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08218 | 126.53 | +3.54% | 2.43x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | CC/USD ⭐ | 0.10402 | 114.33 | +1.07% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD | 0.003835 | 100.90 | -0.23% | 2.24x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.003724 | 89.82 | +0.16% | 0.85x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.12195 | 88.70 | +0.54% | 1.89x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | LIGHTER/USD ⭐ | 2.552 | 87.31 | +0.39% | 1.15x | STRONG 84/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 68.82 | 81.08 | +0.28% | 0.81x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1648.85 | 75.18 | +0.43% | 0.42x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0479553 | 73.37 | +0.40% | 1.28x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | XLM/USD | 0.110821 | 72.07 | +0.36% | 0.89x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | DASH/USD | 35.595 | 71.16 | -0.80% | 0.49x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.77051 | 70.75 | +0.34% | 1.15x | STRONG 70/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08222 | 98.73 | +3.54% | 2.43x | 20680 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | CC/USD ⭐ | 0.1041 | 96.81 | +1.07% | 2.28x | 15944 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.12194 | 86.49 | +0.54% | 1.89x | 12475 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | LIGHTER/USD ⭐ | 2.553 | 82.13 | +0.39% | 1.15x | 7321 | STRONG 81/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD, CC/USD, ALGO/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

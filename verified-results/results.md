# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T16:46:45.207058+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52793815454
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eed44371aab2ae2e83ef19bbb958dcec4a046b3c (atomic ledger/results publication)
**Ledger generation:** 5963 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4315 | 115.760 | 96.710 | +6.67% | +0.81% | 2.79x | 6.6 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 941.43 | 104.416 | 96.651 | +8.86% | +0.44% | 1.55x | 6.7 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09472 | 92.014 | 93.720 | +5.74% | -0.81% | 1.23x | 1.1 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003509 | 88.629 | 89.303 | +7.08% | -0.03% | 0.95x | 5.7 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.336 | 86.250 | 85.093 | +6.23% | +0.85% | 0.69x | 8.5 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11783 | 84.541 | 74.445 | +3.69% | -0.97% | 2.49x | 12.7 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 7 | UNI/USD | 4.7665 | 83.747 | 91.855 | +5.61% | +0.12% | 0.13x | 4.8 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02511 | 79.403 | 72.372 | +6.13% | -0.28% | 1.84x | 4.0 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04201 | 72.252 | 74.393 | +2.94% | -0.31% | 0.94x | 2.4 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1568.55 | 68.130 | 69.235 | +2.11% | -0.24% | 1.01x | 1.0 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 48600.4 | 66.645 | 63.406 | +1.20% | -0.20% | 1.43x | 0.0 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1232 | 65.084 | 68.980 | +5.48% | -0.40% | 0.81x | 16.3 | 2026-12-30T16:46:37.498363+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.710 | 2.4315 | +0.81% | 2.79x |
| 2 | ZEC/USD | 96.651 | 941.43 | +0.44% | 1.55x |
| 3 | CC/USD | 93.720 | 0.09472 | -0.81% | 1.23x |
| 4 | UNI/USD | 91.855 | 4.7665 | +0.12% | 0.13x |
| 5 | PENGU/USD | 89.303 | 0.003509 | -0.03% | 0.95x |
| 6 | LIGHTER/USD | 85.093 | 2.336 | +0.85% | 0.69x |
| 7 | ALGO/USD | 74.445 | 0.11783 | -0.97% | 2.49x |
| 8 | NIGHT/USD | 74.393 | 0.04201 | -0.31% | 0.94x |
| 9 | XPL/USD | 72.372 | 0.02511 | -0.28% | 1.84x |
| 10 | ETH/USD | 69.235 | 1568.55 | -0.24% | 1.01x |
| 11 | ENA/USD | 68.980 | 0.1232 | -0.40% | 0.81x |
| 12 | XBT/USD | 63.406 | 48600.4 | -0.20% | 1.43x |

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

- Persisted scans: 5963; predictions: 57586; observations: 3601142.
- Matured sampled outcomes across 1/6/24/48h: 175693; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52793815454 · **Generation:** 5963 · **Legacy run:** 52793815454
**Main quote time:** 2026-12-30T16:46:45.207058+00:00 · **Legacy report time:** 2026-12-30T16:47:22.182472+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4315 | 115.76 | +0.81% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 941.43 | 104.42 | +0.44% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09472 | 92.01 | -0.81% | 1.23x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | PENGU/USD | 0.003509 | 88.63 | -0.03% | 0.95x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 5 | LIGHTER/USD | 2.336 | 86.25 | +0.85% | 0.69x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.11783 | 84.54 | -0.97% | 2.49x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 7 | UNI/USD | 4.7665 | 83.75 | +0.12% | 0.13x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | XPL/USD | 0.02511 | 79.40 | -0.28% | 1.84x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 9 | NIGHT/USD | 0.04201 | 72.25 | -0.31% | 0.94x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1568.55 | 68.13 | -0.24% | 1.01x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 48600.4 | 66.65 | -0.20% | 1.43x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.1232 | 65.08 | -0.40% | 0.81x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4328 | 97.26 | +0.81% | 2.79x | 26167 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 941.36 | 92.07 | +0.44% | 1.55x | 54837 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00945 | 75.41 | +0.11% | 2.38x | 4368 | STRONG 78/100 | HIGH 61/100 | Watch |

**Same-run overlap:** NEAR/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T19:29:36.401996+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49626821716
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** faedcad70c107377aa9ce7edaea113985fa9354b (atomic ledger/results publication)
**Ledger generation:** 4285 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.81 | 104.103 | 98.155 | +6.39% | +1.22% | 0.99x | 3.1 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LINK/USD | 7.1793 | 100.885 | 82.074 | +4.20% | +1.21% | 2.28x | 4.7 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10011 | 95.844 | 96.001 | +10.01% | +0.43% | 0.77x | 8.0 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3785 | 92.118 | 77.964 | +3.61% | +1.53% | 1.65x | 4.6 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | FARTCOIN/USD | 0.05942 | 87.846 | 73.517 | +9.01% | +1.60% | 1.63x | 20.2 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | VVV/USD | 22.994 | 85.248 | 89.998 | +6.85% | +0.58% | 0.23x | 8.3 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | QNT/USD | 115.56 | 83.009 | 72.585 | +3.93% | +0.47% | 1.81x | 6.1 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1413.58 | 79.151 | 70.153 | +2.17% | +0.44% | 1.68x | 0.1 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | CRV/USD | 0.1251 | 78.372 | 76.079 | +7.30% | +2.07% | 0.19x | 9.6 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | STRK/USD | 0.04484 | 76.118 | 77.583 | +5.93% | -1.34% | 1.52x | 17.9 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07357 | 66.957 | 72.905 | +5.18% | +0.55% | 0.13x | 6.8 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LTC/USD | 39.96 | 65.372 | 59.935 | +0.88% | +0.58% | 1.25x | 2.5 | 2026-12-15T19:29:28.040123+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.155 | 64.81 | +1.22% | 0.99x |
| 2 | ALGO/USD | 96.001 | 0.10011 | +0.43% | 0.77x |
| 3 | VVV/USD | 89.998 | 22.994 | +0.58% | 0.23x |
| 4 | LINK/USD | 82.074 | 7.1793 | +1.21% | 2.28x |
| 5 | NEAR/USD | 77.964 | 2.3785 | +1.53% | 1.65x |
| 6 | STRK/USD | 77.583 | 0.04484 | -1.34% | 1.52x |
| 7 | CRV/USD | 76.079 | 0.1251 | +2.07% | 0.19x |
| 8 | FARTCOIN/USD | 73.517 | 0.05942 | +1.60% | 1.63x |
| 9 | CC/USD | 72.905 | 0.07357 | +0.55% | 0.13x |
| 10 | QNT/USD | 72.585 | 115.56 | +0.47% | 1.81x |
| 11 | ETH/USD | 70.153 | 1413.58 | +0.44% | 1.68x |
| 12 | LTC/USD | 59.935 | 39.96 | +0.58% | 1.25x |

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

- Persisted scans: 4285; predictions: 41332; observations: 2591311.
- Matured sampled outcomes across 1/6/24/48h: 122309; gap abstentions: 38215. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49626821716 · **Generation:** 4285 · **Legacy run:** 49626821716
**Main quote time:** 2026-12-15T19:29:36.401996+00:00 · **Legacy report time:** 2026-12-15T19:29:59.246694+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.81 | 104.10 | +1.22% | 0.99x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | LINK/USD ⭐ | 7.1793 | 100.89 | +1.21% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.10011 | 95.84 | +0.43% | 0.77x | STRONG 78/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.3785 | 92.12 | +1.53% | 1.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | FARTCOIN/USD ⭐ | 0.05942 | 87.85 | +1.60% | 1.63x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 6 | VVV/USD | 22.994 | 85.25 | +0.58% | 0.23x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 7 | QNT/USD ⭐ | 115.56 | 83.01 | +0.47% | 1.81x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1413.58 | 79.15 | +0.44% | 1.68x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | CRV/USD | 0.1251 | 78.37 | +2.07% | 0.19x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |
| 10 | STRK/USD | 0.04484 | 76.12 | -1.34% | 1.52x | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing |
| 11 | CC/USD | 0.07357 | 66.96 | +0.55% | 0.13x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | LTC/USD | 39.96 | 65.37 | +0.58% | 1.25x | MODERATE 68/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.1793 | 96.58 | +1.21% | 2.28x | 8621 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 3.9534 | 93.98 | +1.38% | 3.78x | 9136 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEARL/USD | 1.6353 | 92.90 | +0.21% | 2.11x | 7666 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.3722 | 88.28 | +1.53% | 1.65x | 25589 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 115.54 | 87.32 | +0.47% | 1.81x | 7559 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | FARTCOIN/USD ⭐ | 0.0594 | 82.52 | +1.60% | 1.63x | 2848 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1412.74 | 81.21 | +0.44% | 1.68x | 49355 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | INJ/USD | 4.778 | 78.66 | +0.67% | 1.26x | 5886 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, NEAR/USD, FARTCOIN/USD, QNT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

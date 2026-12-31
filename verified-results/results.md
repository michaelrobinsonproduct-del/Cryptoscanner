# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T12:33:05.759351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52964117694
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ade4e4a4bb58a23e9639d2aeebdf2c5a695066ba (atomic ledger/results publication)
**Ledger generation:** 6050 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003822 | 117.322 | 91.363 | +9.76% | +2.19% | 8.87x | 10.4 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1050.29 | 109.952 | 97.284 | +7.90% | -0.47% | 2.96x | 5.4 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 71.29 | 102.622 | 99.299 | +7.74% | -0.25% | 1.46x | 1.4 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.531 | 89.722 | 77.402 | +5.20% | +0.08% | 2.19x | 11.9 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.10537 | 88.223 | 97.148 | +8.26% | -0.42% | 0.32x | 5.7 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1636.4 | 82.278 | 72.756 | +2.62% | -0.18% | 2.04x | 1.2 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.8 | 80.002 | 71.009 | +2.40% | +0.28% | 1.76x | 1.6 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | DASH/USD | 36.1 | 78.577 | 86.894 | +5.51% | -0.19% | 0.27x | 7.8 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6609 | 75.274 | 81.754 | +4.39% | -0.20% | 0.45x | 7.9 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 41.65 | 75.126 | 79.770 | +3.71% | -0.02% | 0.55x | 2.4 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 50896.2 | 72.871 | 68.286 | +1.90% | -0.24% | 1.58x | 0.0 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0479006 | 65.044 | 66.807 | +1.85% | -0.08% | 0.86x | 0.3 | 2026-12-31T12:32:57.549180+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.299 | 71.29 | -0.25% | 1.46x |
| 2 | ZEC/USD | 97.284 | 1050.29 | -0.47% | 2.96x |
| 3 | CC/USD | 97.148 | 0.10537 | -0.42% | 0.32x |
| 4 | PUMP/USD | 91.363 | 0.003822 | +2.19% | 8.87x |
| 5 | DASH/USD | 86.894 | 36.1 | -0.19% | 0.27x |
| 6 | NEAR/USD | 81.754 | 2.6609 | -0.20% | 0.45x |
| 7 | LTC/USD | 79.770 | 41.65 | -0.02% | 0.55x |
| 8 | LIGHTER/USD | 77.402 | 2.531 | +0.08% | 2.19x |
| 9 | ETH/USD | 72.756 | 1636.4 | -0.18% | 2.04x |
| 10 | SOL/USD | 71.009 | 61.8 | +0.28% | 1.76x |
| 11 | XBT/USD | 68.286 | 50896.2 | -0.24% | 1.58x |
| 12 | XDG/USD | 66.807 | 0.0479006 | -0.08% | 0.86x |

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

- Persisted scans: 6050; predictions: 58620; observations: 3653792.
- Matured sampled outcomes across 1/6/24/48h: 180340; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1252 (sampled only; not a success-rate estimate).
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

**Writer:** 52964117694 · **Generation:** 6050 · **Legacy run:** 52964117694
**Main quote time:** 2026-12-31T12:33:05.759351+00:00 · **Legacy report time:** 2026-12-31T12:33:44.142071+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003822 | 117.32 | +2.19% | 8.87x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 1050.29 | 109.95 | -0.47% | 2.96x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 71.29 | 102.62 | -0.25% | 1.46x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.531 | 89.72 | +0.08% | 2.19x | STRONG 95/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.10537 | 88.22 | -0.42% | 0.32x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1636.4 | 82.28 | -0.18% | 2.04x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD ⭐ | 61.8 | 80.00 | +0.28% | 1.76x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | DASH/USD | 36.1 | 78.58 | -0.19% | 0.27x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.6609 | 75.27 | -0.20% | 0.45x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 41.65 | 75.13 | -0.02% | 0.55x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 50896.2 | 72.87 | -0.24% | 1.58x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0479006 | 65.04 | -0.08% | 0.86x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003828 | 97.55 | +2.19% | 8.87x | 7108 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.53 | 85.18 | +0.08% | 2.19x | 7435 | STRONG 93/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD ⭐ | 61.81 | 81.67 | +0.28% | 1.76x | 36000 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, LIGHTER/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T03:06:13.093457+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52890394541
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed0506cf6bc92de821369a7da81e15903e8f5376 (atomic ledger/results publication)
**Ledger generation:** 6010 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10464 | 103.549 | 94.741 | +7.51% | +1.05% | 1.36x | 10.5 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.12258 | 90.579 | 71.843 | +4.22% | +0.75% | 2.71x | 25.4 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003728 | 90.245 | 89.276 | +7.06% | -0.08% | 1.14x | 13.4 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003852 | 88.483 | 88.399 | +8.45% | -0.16% | 1.09x | 7.8 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.548 | 81.023 | 82.675 | +5.90% | -0.08% | 0.87x | 11.8 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.6519 | 78.879 | 78.703 | +4.03% | +0.29% | 0.87x | 9.1 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0477648 | 78.137 | 65.680 | +1.56% | -0.15% | 2.32x | 0.3 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ACU/USD | 0.1135 | 77.172 | 73.870 | +7.99% | +0.27% | 1.20x | 17.6 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 9 | HYPE/USD | 68.75 | 74.415 | 81.566 | +3.90% | -0.19% | 0.38x | 1.5 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1643.75 | 73.585 | 76.351 | +3.08% | -0.35% | 0.90x | 0.5 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | DASH/USD | 35.483 | 72.457 | 78.124 | +3.71% | -0.18% | 0.52x | 5.6 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5706 | 65.243 | 73.281 | +2.74% | -0.07% | 0.23x | 1.8 | 2026-12-31T03:06:04.669689+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 94.741 | 0.10464 | +1.05% | 1.36x |
| 2 | PUMP/USD | 89.276 | 0.003728 | -0.08% | 1.14x |
| 3 | PENGU/USD | 88.399 | 0.003852 | -0.16% | 1.09x |
| 4 | LIGHTER/USD | 82.675 | 2.548 | -0.08% | 0.87x |
| 5 | HYPE/USD | 81.566 | 68.75 | -0.19% | 0.38x |
| 6 | NEAR/USD | 78.703 | 2.6519 | +0.29% | 0.87x |
| 7 | DASH/USD | 78.124 | 35.483 | -0.18% | 0.52x |
| 8 | ETH/USD | 76.351 | 1643.75 | -0.35% | 0.90x |
| 9 | ACU/USD | 73.870 | 0.1135 | +0.27% | 1.20x |
| 10 | SUI/USD | 73.281 | 0.5706 | -0.07% | 0.23x |
| 11 | ALGO/USD | 71.843 | 0.12258 | +0.75% | 2.71x |
| 12 | XDG/USD | 65.680 | 0.0477648 | -0.15% | 2.32x |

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

- Persisted scans: 6010; predictions: 58140; observations: 3629581.
- Matured sampled outcomes across 1/6/24/48h: 178035; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1186 (sampled only; not a success-rate estimate).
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

**Writer:** 52890394541 · **Generation:** 6010 · **Legacy run:** 52890394541
**Main quote time:** 2026-12-31T03:06:13.093457+00:00 · **Legacy report time:** 2026-12-31T03:07:00.681810+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10464 | 103.55 | +1.05% | 1.36x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.12258 | 90.58 | +0.75% | 2.71x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | PUMP/USD | 0.003728 | 90.24 | -0.08% | 1.14x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 4 | PENGU/USD | 0.003852 | 88.48 | -0.16% | 1.09x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | LIGHTER/USD | 2.548 | 81.02 | -0.08% | 0.87x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 6 | NEAR/USD | 2.6519 | 78.88 | +0.29% | 0.87x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0477648 | 78.14 | -0.15% | 2.32x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | ACU/USD ⭐ | 0.1135 | 77.17 | +0.27% | 1.20x | STRONG 79/100 | HIGH 68/100 | Watch |
| 9 | HYPE/USD | 68.75 | 74.42 | -0.19% | 0.38x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1643.75 | 73.58 | -0.35% | 0.90x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | DASH/USD | 35.483 | 72.46 | -0.18% | 0.52x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.5706 | 65.24 | -0.07% | 0.23x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10457 | 100.00 | +1.05% | 1.36x | 16030 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.08269 | 96.32 | +2.10% | 2.26x | 20880 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.12245 | 94.38 | +0.75% | 2.71x | 12563 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ACU/USD ⭐ | 0.1127 | 76.17 | +0.27% | 1.20x | 20888 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD, ALGO/USD, ACU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

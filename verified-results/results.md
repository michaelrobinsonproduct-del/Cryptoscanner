# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:53:49.411095+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52715180983
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b9eb71e7ab375639d2c1f55ab7bc320576a89a14 (atomic ledger/results publication)
**Ledger generation:** 5920 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09972 | 117.175 | 99.499 | +11.32% | +0.54% | 4.56x | 1.0 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04529 | 109.014 | 92.236 | +10.98% | +0.36% | 2.51x | 13.2 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.06454 | 105.819 | 90.896 | +9.99% | -0.02% | 3.08x | 9.3 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 957.88 | 103.151 | 99.948 | +10.76% | +0.80% | 0.92x | 0.1 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11992 | 95.462 | 90.758 | +5.53% | +1.78% | 0.58x | 5.9 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.00366 | 87.613 | 92.600 | +11.69% | -0.44% | 0.72x | 8.2 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1227 | 83.820 | 68.002 | +5.05% | +0.16% | 3.97x | 8.2 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3812 | 81.261 | 84.131 | +4.46% | +0.09% | 0.67x | 4.2 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | VVV/USD | 36.466 | 78.082 | 67.513 | +2.28% | +0.04% | 2.04x | 6.9 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 60.55 | 76.615 | 68.930 | +2.11% | +0.50% | 1.52x | 1.7 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 39.85 | 74.181 | 57.921 | +1.17% | +0.25% | 6.48x | 2.5 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ETH/USD | 1575.74 | 70.416 | 72.990 | +2.57% | +0.19% | 0.65x | 0.1 | 2026-12-30T08:53:42.600117+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.948 | 957.88 | +0.80% | 0.92x |
| 2 | CC/USD | 99.499 | 0.09972 | +0.54% | 4.56x |
| 3 | PENGU/USD | 92.600 | 0.00366 | -0.44% | 0.72x |
| 4 | NIGHT/USD | 92.236 | 0.04529 | +0.36% | 2.51x |
| 5 | STRK/USD | 90.896 | 0.06454 | -0.02% | 3.08x |
| 6 | ALGO/USD | 90.758 | 0.11992 | +1.78% | 0.58x |
| 7 | NEAR/USD | 84.131 | 2.3812 | +0.09% | 0.67x |
| 8 | ETH/USD | 72.990 | 1575.74 | +0.19% | 0.65x |
| 9 | SOL/USD | 68.930 | 60.55 | +0.50% | 1.52x |
| 10 | ENA/USD | 68.002 | 0.1227 | +0.16% | 3.97x |
| 11 | VVV/USD | 67.513 | 36.466 | +0.04% | 2.04x |
| 12 | LTC/USD | 57.921 | 39.85 | +0.25% | 6.48x |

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

- Persisted scans: 5920; predictions: 57070; observations: 3575158.
- Matured sampled outcomes across 1/6/24/48h: 173928; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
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

**Writer:** 52715180983 · **Generation:** 5920 · **Legacy run:** 52715180983
**Main quote time:** 2026-12-30T08:53:49.411095+00:00 · **Legacy report time:** 2026-12-30T08:54:20.389588+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09972 | 117.17 | +0.54% | 4.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04529 | 109.01 | +0.36% | 2.51x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.06454 | 105.82 | -0.02% | 3.08x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 957.88 | 103.15 | +0.80% | 0.92x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ALGO/USD | 0.11992 | 95.46 | +1.78% | 0.58x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD | 0.00366 | 87.61 | -0.44% | 0.72x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1227 | 83.82 | +0.16% | 3.97x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.3812 | 81.26 | +0.09% | 0.67x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | VVV/USD | 36.466 | 78.08 | +0.04% | 2.04x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD ⭐ | 60.55 | 76.61 | +0.50% | 1.52x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | LTC/USD | 39.85 | 74.18 | +0.25% | 6.48x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | ETH/USD | 1575.74 | 70.42 | +0.19% | 0.65x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09985 | 100.00 | +0.54% | 4.56x | 18599 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04543 | 91.49 | +0.36% | 2.51x | 30518 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | DASH/USD | 33.027 | 82.57 | +0.93% | 1.26x | 3748 | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1227 | 82.53 | +0.16% | 3.97x | 3295 | STRONG 91/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD ⭐ | 60.55 | 77.56 | +0.50% | 1.52x | 28384 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, NIGHT/USD, ENA/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

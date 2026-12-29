# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:12:04.594547+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52438732538
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7634f9a5f8525a39ae9555aca16ea730749e4ed7 (atomic ledger/results publication)
**Ledger generation:** 5746 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11098 | 84.267 | 65.819 | +4.10% | +0.69% | 4.43x | 12.6 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04193 | 69.765 | 51.171 | +2.67% | +0.72% | 2.89x | 23.9 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2232 | 67.755 | 57.186 | +0.77% | +0.87% | 1.62x | 4.5 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | KMNO/USD | 0.01915 | 66.672 | 67.830 | +8.99% | +0.68% | 0.54x | 15.7 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.11267 | 66.153 | 51.481 | +1.95% | +0.88% | 2.03x | 12.4 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 6 | JTO/USD | 0.17649 | 62.286 | 58.970 | +4.56% | +1.51% | 0.58x | 8.0 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | ZEC/USD | 822.71 | 59.056 | 57.919 | +0.70% | +0.57% | 0.83x | 3.9 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 7.61347 | 55.312 | 43.964 | +0.43% | +0.75% | 1.76x | 4.3 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.0894 | 53.228 | 48.077 | +1.02% | +0.21% | 1.41x | 3.4 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.003517 | 52.403 | 52.179 | +0.66% | -0.17% | 1.11x | 8.5 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | QNT/USD | 118.84 | 48.858 | 37.241 | +0.30% | -0.15% | 2.24x | 6.7 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 12 | VVV/USD | 36.948 | 46.181 | 54.685 | +0.63% | -0.17% | 0.23x | 9.5 | 2026-12-29T03:11:56.845706+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KMNO/USD | 67.830 | 0.01915 | +0.68% | 0.54x |
| 2 | ALGO/USD | 65.819 | 0.11098 | +0.69% | 4.43x |
| 3 | JTO/USD | 58.970 | 0.17649 | +1.51% | 0.58x |
| 4 | ZEC/USD | 57.919 | 822.71 | +0.57% | 0.83x |
| 5 | NEAR/USD | 57.186 | 2.2232 | +0.87% | 1.62x |
| 6 | VVV/USD | 54.685 | 36.948 | -0.17% | 0.23x |
| 7 | PUMP/USD | 52.179 | 0.003517 | -0.17% | 1.11x |
| 8 | USELESS/USD | 51.481 | 0.11267 | +0.88% | 2.03x |
| 9 | NIGHT/USD | 51.171 | 0.04193 | +0.72% | 2.89x |
| 10 | CC/USD | 48.077 | 0.0894 | +0.21% | 1.41x |
| 11 | LINK/USD | 43.964 | 7.61347 | +0.75% | 1.76x |
| 12 | QNT/USD | 37.241 | 118.84 | -0.15% | 2.24x |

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

- Persisted scans: 5746; predictions: 55061; observations: 3469950.
- Matured sampled outcomes across 1/6/24/48h: 167885; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52438732538 · **Generation:** 5746 · **Legacy run:** 52438732538
**Main quote time:** 2026-12-29T03:12:04.594547+00:00 · **Legacy report time:** 2026-12-29T03:12:31.714065+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11098 | 84.27 | +0.69% | 4.43x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04193 | 69.77 | +0.72% | 2.89x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.2232 | 67.76 | +0.87% | 1.62x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | KMNO/USD | 0.01915 | 66.67 | +0.68% | 0.54x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 5 | USELESS/USD ⭐ | 0.11267 | 66.15 | +0.88% | 2.03x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 6 | JTO/USD | 0.17649 | 62.29 | +1.51% | 0.58x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 7 | ZEC/USD | 822.71 | 59.06 | +0.57% | 0.83x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 7.61347 | 55.31 | +0.75% | 1.76x | STRONG 73/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.0894 | 53.23 | +0.21% | 1.41x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | PUMP/USD | 0.003517 | 52.40 | -0.17% | 1.11x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | QNT/USD | 118.84 | 48.86 | -0.15% | 2.24x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 12 | VVV/USD | 36.948 | 46.18 | -0.17% | 0.23x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11098 | 88.13 | +0.69% | 4.43x | 6676 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04195 | 83.23 | +0.72% | 2.89x | 29490 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD | 0.00041783 | 77.33 | +1.59% | 1.43x | 3956 | MODERATE 69/100 | EXTREME 89/100 | Do nothing |
| 4 | USELESS/USD ⭐ | 0.1127 | 60.87 | +0.88% | 2.03x | 6136 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 5 | UNI/USD | 4.7348 | 59.26 | +1.49% | 1.15x | 5276 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2232 | 56.78 | +0.87% | 1.62x | 12392 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, NIGHT/USD, NEAR/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

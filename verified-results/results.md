# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T02:55:50.382120+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51712211105
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 35354496404b97f1c412b82ed878108eb7f6a2b8 (atomic ledger/results publication)
**Ledger generation:** 5336 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03766 | 84.472 | 73.275 | +3.72% | +0.53% | 1.85x | 2.7 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BAT/USD | 0.06747 | 63.515 | 64.596 | +7.73% | +1.09% | 0.34x | 25.3 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | XMR/USD | 389.78 | 61.358 | 65.112 | +1.46% | +0.00% | 0.62x | 0.3 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.4 | 59.112 | 56.588 | +0.34% | -0.28% | 1.39x | 1.6 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2592 | 57.436 | 57.530 | +0.65% | -0.10% | 1.04x | 4.0 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003196 | 47.795 | 50.843 | +0.38% | -0.68% | 1.04x | 6.3 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XBT/USD | 49366.5 | 47.445 | 57.602 | +0.37% | -0.39% | 0.18x | 0.0 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08355 | 46.852 | 43.866 | +1.27% | +0.16% | 1.22x | 1.2 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1411 | 43.349 | 33.359 | +0.86% | +0.57% | 1.71x | 7.1 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 10 | CAP/USD | 0.096263 | 30.821 | 37.182 | +0.43% | +0.29% | 0.22x | 1.7 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | UNI/USD | 4.4694 | 26.440 | 39.151 | +0.45% | -0.72% | 0.09x | 5.6 | 2026-12-25T02:55:42.866236+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 73.275 | 0.03766 | +0.53% | 1.85x |
| 2 | XMR/USD | 65.112 | 389.78 | +0.00% | 0.62x |
| 3 | BAT/USD | 64.596 | 0.06747 | +1.09% | 0.34x |
| 4 | XBT/USD | 57.602 | 49366.5 | -0.39% | 0.18x |
| 5 | NEAR/USD | 57.530 | 2.2592 | -0.10% | 1.04x |
| 6 | SOL/USD | 56.588 | 61.4 | -0.28% | 1.39x |
| 7 | PUMP/USD | 50.843 | 0.003196 | -0.68% | 1.04x |
| 8 | CC/USD | 43.866 | 0.08355 | +0.16% | 1.22x |
| 9 | UNI/USD | 39.151 | 4.4694 | -0.72% | 0.09x |
| 10 | CAP/USD | 37.182 | 0.096263 | +0.29% | 0.22x |
| 11 | PONS/USD | 33.359 | 0.1411 | +0.57% | 1.71x |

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

- Persisted scans: 5336; predictions: 51741; observations: 3222418.
- Matured sampled outcomes across 1/6/24/48h: 153766; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51712211105 · **Generation:** 5336 · **Legacy run:** 51712211105
**Main quote time:** 2026-12-25T02:55:50.382120+00:00 · **Legacy report time:** 2026-12-25T02:56:15.249383+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03766 | 84.47 | +0.53% | 1.85x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | BAT/USD | 0.06747 | 63.51 | +1.09% | 0.34x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 3 | XMR/USD | 389.78 | 61.36 | +0.00% | 0.62x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 61.4 | 59.11 | -0.28% | 1.39x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.2592 | 57.44 | -0.10% | 1.04x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | PUMP/USD | 0.003196 | 47.80 | -0.68% | 1.04x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | XBT/USD | 49366.5 | 47.45 | -0.39% | 0.18x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | CC/USD ⭐ | 0.08355 | 46.85 | +0.16% | 1.22x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 9 | PONS/USD | 0.1411 | 43.35 | +0.57% | 1.71x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 10 | CAP/USD | 0.096263 | 30.82 | +0.29% | 0.22x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 11 | UNI/USD | 4.4694 | 26.44 | -0.72% | 0.09x | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03763 | 91.46 | +0.53% | 1.85x | 19427 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08339 | 49.82 | +0.16% | 1.22x | 6574 | MODERATE 60/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T08:11:28.568488+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48950288548
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4f51019aab7adf0f9b2696037d6ae4a93a9ab418 (atomic ledger/results publication)
**Ledger generation:** 3881 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.132 | 83.505 | 72.594 | +10.46% | +1.70% | 1.24x | 7.6 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ZEC/USD | 743.33 | 75.233 | 78.680 | +3.68% | +0.32% | 0.50x | 4.2 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.839 | 73.603 | 59.031 | +2.80% | -0.09% | 5.17x | 1.7 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0476941 | 64.021 | 50.517 | +0.88% | +0.21% | 2.25x | 0.0 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 57.88 | 63.236 | 61.345 | +1.03% | +0.02% | 1.18x | 1.7 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.651e-06 | 62.546 | 46.469 | +1.44% | +0.30% | 2.46x | 2.7 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77907 | 61.738 | 59.439 | +0.64% | +0.11% | 1.17x | 0.1 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 47487.9 | 57.813 | 63.270 | +1.18% | +0.08% | 0.41x | 0.0 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1459.45 | 55.089 | 60.111 | +0.74% | +0.05% | 0.47x | 0.1 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 3.7825 | 51.383 | 38.735 | +0.29% | -0.47% | 10.73x | 2.6 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.25661 | 48.832 | 54.803 | +0.40% | -0.00% | 0.40x | 2.6 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.125605 | 48.242 | 47.845 | +0.41% | +0.03% | 1.03x | 2.6 | 2026-12-12T08:11:20.219079+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 78.680 | 743.33 | +0.32% | 0.50x |
| 2 | PONS/USD | 72.594 | 0.132 | +1.70% | 1.24x |
| 3 | XBT/USD | 63.270 | 47487.9 | +0.08% | 0.41x |
| 4 | SOL/USD | 61.345 | 57.88 | +0.02% | 1.18x |
| 5 | ETH/USD | 60.111 | 1459.45 | +0.05% | 0.47x |
| 6 | XRP/USD | 59.439 | 0.77907 | +0.11% | 1.17x |
| 7 | AVAX/USD | 59.031 | 5.839 | -0.09% | 5.17x |
| 8 | LINK/USD | 54.803 | 7.25661 | -0.00% | 0.40x |
| 9 | XDG/USD | 50.517 | 0.0476941 | +0.21% | 2.25x |
| 10 | ADA/USD | 47.845 | 0.125605 | +0.03% | 1.03x |
| 11 | PEPE/USD | 46.469 | 3.651e-06 | +0.30% | 2.46x |
| 12 | UNI/USD | 38.735 | 3.7825 | -0.47% | 10.73x |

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

- Persisted scans: 3881; predictions: 36809; observations: 2348766.
- Matured sampled outcomes across 1/6/24/48h: 106399; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 792 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48950288548 · **Generation:** 3881 · **Legacy run:** 48950288548
**Main quote time:** 2026-12-12T08:11:28.568488+00:00 · **Legacy report time:** 2026-12-12T08:12:06.315954+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.132 | 83.51 | +1.70% | 1.24x | STRONG 87/100 | VERY_HIGH 74/100 | Watch |
| 2 | ZEC/USD | 743.33 | 75.23 | +0.32% | 0.50x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | AVAX/USD | 5.839 | 73.60 | -0.09% | 5.17x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0476941 | 64.02 | +0.21% | 2.25x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD | 57.88 | 63.24 | +0.02% | 1.18x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | PEPE/USD | 3.651e-06 | 62.55 | +0.30% | 2.46x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.77907 | 61.74 | +0.11% | 1.17x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 47487.9 | 57.81 | +0.08% | 0.41x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1459.45 | 55.09 | +0.05% | 0.47x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 3.7825 | 51.38 | -0.47% | 10.73x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.25661 | 48.83 | -0.00% | 0.40x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.125605 | 48.24 | +0.03% | 1.03x | MODERATE 49/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1311 | 76.90 | +1.70% | 1.24x | 4991 | STRONG 78/100 | VERY_HIGH 80/100 | Watch |
| 2 | SYRUP/USD | 0.06989 | 73.19 | +0.13% | 1.81x | 2490 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0477063 | 61.66 | +0.21% | 2.25x | 4904 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.77926 | 60.02 | +0.11% | 1.17x | 24691 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PONS/USD, XDG/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

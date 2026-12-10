# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T17:46:52.777334+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48606842753
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 89e74fd23111896d12ef637292a3cce372bc5cb3 (atomic ledger/results publication)
**Ledger generation:** 3702 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0901 | 84.719 | 63.548 | +3.68% | +1.58% | 2.33x | 11.1 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.099162 | 83.223 | 86.380 | +6.47% | -0.45% | 0.91x | 6.1 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04589 | 83.193 | 71.459 | +6.52% | +1.49% | 1.43x | 32.8 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02483 | 74.311 | 34.311 | +1.06% | +5.79% | 2.98x | 12.1 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.2963 | 56.529 | 56.520 | +4.63% | +0.89% | 0.56x | 20.3 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.09574 | 53.662 | 54.700 | +1.78% | +1.15% | 0.32x | 10.4 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.77432 | 50.730 | 49.135 | +1.28% | +0.31% | 1.00x | 8.1 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDC/USD | 0.02422 | 50.489 | 35.283 | +1.21% | +0.04% | 4.79x | 12.4 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 9 | APE/USD | 0.05167 | 49.073 | 65.799 | +6.23% | -1.90% | 0.28x | 21.3 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | WEAK 20/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5412 | 43.793 | 41.509 | +0.50% | +0.76% | 0.85x | 1.8 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 11 | JTO/USD | 0.15988 | 43.746 | 49.518 | +4.09% | -1.56% | 1.21x | 20.0 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | WEAK 22/100 | EXTREME 96/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.4617 | 38.068 | 38.493 | +1.61% | +0.03% | 0.94x | 11.0 | 2026-12-10T17:46:44.361875+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 86.380 | 0.099162 | -0.45% | 0.91x |
| 2 | STRK/USD | 71.459 | 0.04589 | +1.49% | 1.43x |
| 3 | APE/USD | 65.799 | 0.05167 | -1.90% | 0.28x |
| 4 | FET/USD | 63.548 | 0.0901 | +1.58% | 2.33x |
| 5 | GRASS/USD | 56.520 | 0.2963 | +0.89% | 0.56x |
| 6 | ALGO/USD | 54.700 | 0.09574 | +1.15% | 0.32x |
| 7 | JTO/USD | 49.518 | 0.15988 | -1.56% | 1.21x |
| 8 | DGAI/USD | 49.135 | 0.77432 | +0.31% | 1.00x |
| 9 | DOT/USD | 41.509 | 0.5412 | +0.76% | 0.85x |
| 10 | PEARL/USD | 38.493 | 1.4617 | +0.03% | 0.94x |
| 11 | XDC/USD | 35.283 | 0.02422 | +0.04% | 4.79x |
| 12 | XPL/USD | 34.311 | 0.02483 | +5.79% | 2.98x |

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

- Persisted scans: 3702; predictions: 34809; observations: 2241866.
- Matured sampled outcomes across 1/6/24/48h: 98203; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48606842753 · **Generation:** 3702 · **Legacy run:** 48606842753
**Main quote time:** 2026-12-10T17:46:52.777334+00:00 · **Legacy report time:** 2026-12-10T17:47:36.702779+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0901 | 84.72 | +1.58% | 2.33x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD | 0.099162 | 83.22 | -0.45% | 0.91x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04589 | 83.19 | +1.49% | 1.43x | STRONG 87/100 | HIGH 67/100 | Watch |
| 4 | XPL/USD ⭐ | 0.02483 | 74.31 | +5.79% | 2.98x | STRONG 97/100 | VERY_HIGH 76/100 | Watch |
| 5 | GRASS/USD | 0.2963 | 56.53 | +0.89% | 0.56x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 6 | ALGO/USD | 0.09574 | 53.66 | +1.15% | 0.32x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.77432 | 50.73 | +0.31% | 1.00x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | XDC/USD | 0.02422 | 50.49 | +0.04% | 4.79x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 9 | APE/USD | 0.05167 | 49.07 | -1.90% | 0.28x | WEAK 20/100 | EXTREME 97/100 | Do nothing |
| 10 | DOT/USD | 0.5412 | 43.79 | +0.76% | 0.85x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 11 | JTO/USD | 0.15988 | 43.75 | -1.56% | 1.21x | WEAK 22/100 | EXTREME 96/100 | Do nothing |
| 12 | PEARL/USD | 1.4617 | 38.07 | +0.03% | 0.94x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0901 | 84.23 | +1.58% | 2.33x | 6838 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04589 | 83.89 | +1.49% | 1.43x | 6891 | STRONG 82/100 | HIGH 67/100 | Watch |
| 3 | XPL/USD ⭐ | 0.02489 | 62.27 | +5.79% | 2.98x | 4451 | STRONG 96/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.77617 | 49.76 | +0.31% | 1.00x | 38849 | MODERATE 55/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** FET/USD, STRK/USD, XPL/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

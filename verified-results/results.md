# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:49:16.869759+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51165317274
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f63f04f3c03215d651890e470f4831f1e09007da (atomic ledger/results publication)
**Ledger generation:** 5065 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0499058 | 102.124 | 84.830 | +4.64% | +0.46% | 2.65x | 2.9 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10632 | 101.487 | 97.648 | +10.30% | -0.65% | 1.71x | 4.7 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 30.151 | 98.829 | 71.639 | +3.58% | +2.44% | 3.60x | 8.6 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 46609.2 | 96.669 | 80.057 | +3.58% | +0.32% | 6.28x | 0.0 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | OP/USD | 0.06206 | 93.587 | 72.221 | +6.27% | +1.27% | 4.75x | 4.8 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 66.98 | 92.673 | 73.696 | +2.78% | +0.80% | 2.61x | 1.5 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | GRASS/USD | 0.3126 | 89.581 | 70.232 | +6.51% | +0.87% | 3.25x | 16.1 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 95/100 | HIGH 66/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1511.94 | 84.463 | 65.941 | +1.76% | +0.70% | 4.46x | 2.8 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ONDO/USD | 0.15581 | 83.710 | 86.795 | +5.51% | -0.60% | 0.99x | 13.5 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | STRK/USD | 0.05234 | 80.204 | 70.744 | +7.50% | -1.11% | 8.13x | 28.7 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7633 | 79.606 | 63.196 | +1.28% | +0.28% | 5.51x | 1.6 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ANTS/USD | 0.3338 | 76.882 | 71.464 | +9.16% | -1.92% | 5.60x | 9.0 | 2026-12-22T20:49:07.831615+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.648 | 0.10632 | -0.65% | 1.71x |
| 2 | ONDO/USD | 86.795 | 0.15581 | -0.60% | 0.99x |
| 3 | XDG/USD | 84.830 | 0.0499058 | +0.46% | 2.65x |
| 4 | XBT/USD | 80.057 | 46609.2 | +0.32% | 6.28x |
| 5 | HYPE/USD | 73.696 | 66.98 | +0.80% | 2.61x |
| 6 | OP/USD | 72.221 | 0.06206 | +1.27% | 4.75x |
| 7 | VVV/USD | 71.639 | 30.151 | +2.44% | 3.60x |
| 8 | ANTS/USD | 71.464 | 0.3338 | -1.92% | 5.60x |
| 9 | STRK/USD | 70.744 | 0.05234 | -1.11% | 8.13x |
| 10 | GRASS/USD | 70.232 | 0.3126 | +0.87% | 3.25x |
| 11 | ETH/USD | 65.941 | 1511.94 | +0.70% | 4.46x |
| 12 | XRP/USD | 63.196 | 0.7633 | +0.28% | 5.51x |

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

- Persisted scans: 5065; predictions: 49405; observations: 3059430.
- Matured sampled outcomes across 1/6/24/48h: 144376; gap abstentions: 49236. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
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

**Writer:** 51165317274 · **Generation:** 5065 · **Legacy run:** 51165317274
**Main quote time:** 2026-12-22T20:49:16.869759+00:00 · **Legacy report time:** 2026-12-22T20:50:09.437044+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0499058 | 102.12 | +0.46% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.10632 | 101.49 | -0.65% | 1.71x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD ⭐ | 30.151 | 98.83 | +2.44% | 3.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 46609.2 | 96.67 | +0.32% | 6.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | OP/USD | 0.06206 | 93.59 | +1.27% | 4.75x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 66.98 | 92.67 | +0.80% | 2.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | GRASS/USD | 0.3126 | 89.58 | +0.87% | 3.25x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1511.94 | 84.46 | +0.70% | 4.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ONDO/USD | 0.15581 | 83.71 | -0.60% | 0.99x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 10 | STRK/USD ⭐ | 0.05234 | 80.20 | -1.11% | 8.13x | STRONG 70/100 | VERY_HIGH 77/100 | Watch |
| 11 | XRP/USD | 0.7633 | 79.61 | +0.28% | 5.51x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 12 | ANTS/USD | 0.3338 | 76.88 | -1.92% | 5.60x | MODERATE 68/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46671 | 100.00 | +0.66% | 4.97x | 158506 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0499533 | 95.55 | +1.07% | 3.93x | 7016 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 67.09 | 88.71 | +0.28% | 2.62x | 10473 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 30.109 | 87.95 | +1.38% | 3.15x | 6963 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1513.98 | 81.53 | +0.86% | 4.74x | 46163 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.05239 | 78.95 | +0.83% | 1.10x | 5671 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 7 | LTC/USD | 42.89 | 77.10 | +0.70% | 1.90x | 12378 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD | 4.032e-06 | 74.98 | +0.37% | 1.84x | 3779 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.08278 | 72.45 | +0.18% | 2.08x | 9381 | STRONG 76/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XDG/USD, VVV/USD, XBT/USD, HYPE/USD, ETH/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

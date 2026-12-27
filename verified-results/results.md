# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T16:18:13.594787+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52135343144
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 829af6456e3b008c0fddc0f7bc2d15d04f1dcdac (atomic ledger/results publication)
**Ledger generation:** 5587 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003286 | 92.707 | 64.982 | +5.02% | +2.54% | 4.22x | 9.1 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1598.96 | 79.310 | 64.213 | +1.32% | +0.02% | 2.94x | 0.1 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03949 | 70.959 | 60.818 | +3.00% | +0.61% | 1.71x | 2.5 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5748 | 64.567 | 47.736 | +0.81% | +0.37% | 23.21x | 1.7 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.7092 | 63.864 | 61.495 | +7.42% | +1.61% | 0.43x | 31.3 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 812.85 | 61.787 | 61.238 | +1.15% | +0.39% | 0.86x | 3.6 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.82 | 60.128 | 64.692 | +1.50% | +0.15% | 0.47x | 1.6 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.88566 | 58.065 | 42.638 | +0.89% | +0.09% | 7.34x | 3.7 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 49946.5 | 57.986 | 64.197 | +1.32% | +0.15% | 0.30x | 0.0 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.71356 | 57.553 | 58.742 | +3.55% | -0.24% | 1.00x | 18.5 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | XMR/USD | 391.59 | 53.133 | 56.396 | +0.64% | +0.38% | 0.48x | 6.1 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.781 | 49.752 | 34.665 | +0.45% | +0.02% | 7.63x | 5.2 | 2026-12-27T16:18:06.606785+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 64.982 | 0.003286 | +2.54% | 4.22x |
| 2 | SOL/USD | 64.692 | 60.82 | +0.15% | 0.47x |
| 3 | ETH/USD | 64.213 | 1598.96 | +0.02% | 2.94x |
| 4 | XBT/USD | 64.197 | 49946.5 | +0.15% | 0.30x |
| 5 | PIEVERSE/USD | 61.495 | 4.7092 | +1.61% | 0.43x |
| 6 | ZEC/USD | 61.238 | 812.85 | +0.39% | 0.86x |
| 7 | NIGHT/USD | 60.818 | 0.03949 | +0.61% | 1.71x |
| 8 | DGAI/USD | 58.742 | 0.71356 | -0.24% | 1.00x |
| 9 | XMR/USD | 56.396 | 391.59 | +0.38% | 0.48x |
| 10 | SUI/USD | 47.736 | 0.5748 | +0.37% | 23.21x |
| 11 | LINK/USD | 42.638 | 7.88566 | +0.09% | 7.34x |
| 12 | AVAX/USD | 34.665 | 5.781 | +0.02% | 7.63x |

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

- Persisted scans: 5587; predictions: 53916; observations: 3373843.
- Matured sampled outcomes across 1/6/24/48h: 163495; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52135343144 · **Generation:** 5587 · **Legacy run:** 52135343144
**Main quote time:** 2026-12-27T16:18:13.594787+00:00 · **Legacy report time:** 2026-12-27T16:18:47.415315+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003286 | 92.71 | +2.54% | 4.22x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ETH/USD | 1598.96 | 79.31 | +0.02% | 2.94x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03949 | 70.96 | +0.61% | 1.71x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5748 | 64.57 | +0.37% | 23.21x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | PIEVERSE/USD | 4.7092 | 63.86 | +1.61% | 0.43x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 6 | ZEC/USD | 812.85 | 61.79 | +0.39% | 0.86x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 60.82 | 60.13 | +0.15% | 0.47x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.88566 | 58.06 | +0.09% | 7.34x | STRONG 74/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD | 49946.5 | 57.99 | +0.15% | 0.30x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | DGAI/USD | 0.71356 | 57.55 | -0.24% | 1.00x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | XMR/USD | 391.59 | 53.13 | +0.38% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.781 | 49.75 | +0.02% | 7.63x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.00329 | 97.09 | +2.54% | 4.22x | 2625 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03952 | 70.35 | +0.61% | 1.71x | 25241 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5749 | 60.29 | +0.37% | 23.21x | 3713 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, NIGHT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

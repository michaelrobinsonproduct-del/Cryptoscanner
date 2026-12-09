# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:39:07.795387+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48262140294
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d4b4ef5b144fb9798005db7676603abcb21e8565 (atomic ledger/results publication)
**Ledger generation:** 3522 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.2954 | 80.470 | 56.583 | +5.69% | +3.19% | 1.79x | 30.5 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ETH/USD | 1440.83 | 78.695 | 61.067 | +0.87% | +0.53% | 6.10x | 0.1 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ONDO/USD | 0.23461 | 76.985 | 62.599 | +4.31% | -0.12% | 34.56x | 9.4 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 60.33 | 74.881 | 61.795 | +1.09% | +0.22% | 2.20x | 1.7 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ANTS/USD | 0.3353 | 74.629 | 76.523 | +11.25% | -1.25% | 1.44x | 6.0 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 6 | XBT/USD | 48254.1 | 72.987 | 69.203 | +2.03% | +0.45% | 1.16x | 0.0 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1204 | 66.582 | 67.933 | +11.38% | +0.00% | 0.86x | 16.7 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024114 | 64.311 | 44.145 | +2.10% | +1.03% | 15.17x | 2.5 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79814 | 61.541 | 63.236 | +1.22% | +0.12% | 0.77x | 0.6 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | APE/USD | 0.04299 | 61.311 | 67.065 | +6.75% | -0.60% | 0.72x | 21.0 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | WEAK 26/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 60.62 | 60.494 | 67.866 | +2.19% | +0.35% | 0.09x | 4.9 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0487478 | 57.484 | 51.258 | +0.46% | +0.22% | 1.51x | 1.1 | 2026-12-09T08:38:58.252350+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 76.523 | 0.3353 | -1.25% | 1.44x |
| 2 | XBT/USD | 69.203 | 48254.1 | +0.45% | 1.16x |
| 3 | PONS/USD | 67.933 | 0.1204 | +0.00% | 0.86x |
| 4 | HYPE/USD | 67.866 | 60.62 | +0.35% | 0.09x |
| 5 | APE/USD | 67.065 | 0.04299 | -0.60% | 0.72x |
| 6 | XRP/USD | 63.236 | 0.79814 | +0.12% | 0.77x |
| 7 | ONDO/USD | 62.599 | 0.23461 | -0.12% | 34.56x |
| 8 | SOL/USD | 61.795 | 60.33 | +0.22% | 2.20x |
| 9 | ETH/USD | 61.067 | 1440.83 | +0.53% | 6.10x |
| 10 | ICNT/USD | 56.583 | 0.2954 | +3.19% | 1.79x |
| 11 | XDG/USD | 51.258 | 0.0487478 | +0.22% | 1.51x |
| 12 | SENT/USD | 44.145 | 0.024114 | +1.03% | 15.17x |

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

- Persisted scans: 3522; predictions: 32992; observations: 2134794.
- Matured sampled outcomes across 1/6/24/48h: 93134; gap abstentions: 35725. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48262140294 · **Generation:** 3522 · **Legacy run:** 48262140294
**Main quote time:** 2026-12-09T08:39:07.795387+00:00 · **Legacy report time:** 2026-12-09T08:39:39.857777+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.2954 | 80.47 | +3.19% | 1.79x | STRONG 85/100 | VERY_HIGH 82/100 | Watch |
| 2 | ETH/USD ⭐ | 1440.83 | 78.70 | +0.53% | 6.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD | 0.23461 | 76.98 | -0.12% | 34.56x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD ⭐ | 60.33 | 74.88 | +0.22% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ANTS/USD | 0.3353 | 74.63 | -1.25% | 1.44x | MODERATE 57/100 | VERY_HIGH 70/100 | Do nothing |
| 6 | XBT/USD ⭐ | 48254.1 | 72.99 | +0.45% | 1.16x | STRONG 81/100 | HIGH 62/100 | Watch |
| 7 | PONS/USD | 0.1204 | 66.58 | +0.00% | 0.86x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 8 | SENT/USD ⭐ | 0.024114 | 64.31 | +1.03% | 15.17x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 9 | XRP/USD | 0.79814 | 61.54 | +0.12% | 0.77x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 10 | APE/USD | 0.04299 | 61.31 | -0.60% | 0.72x | WEAK 26/100 | EXTREME 93/100 | Do nothing |
| 11 | HYPE/USD | 60.62 | 60.49 | +0.35% | 0.09x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0487478 | 57.48 | +0.22% | 1.51x | STRONG 74/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.089 | 84.32 | +0.77% | 4.85x | 2656 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.2942 | 82.37 | +3.19% | 1.79x | 4025 | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 3 | XBT/USD ⭐ | 48215.3 | 77.30 | +0.45% | 1.16x | 134806 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | SENT/USD ⭐ | 0.024109 | 71.77 | +1.03% | 15.17x | 3034 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1440.65 | 71.75 | +0.53% | 6.10x | 45599 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 60.31 | 66.80 | +0.22% | 2.20x | 40046 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ICNT/USD, ETH/USD, SOL/USD, XBT/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

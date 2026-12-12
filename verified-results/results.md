# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T08:55:54.576569+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48954326087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ccb6e6bdf7701fa9c1513d558ecdf08765eaa4d2 (atomic ledger/results publication)
**Ledger generation:** 3884 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 747.66 | 96.882 | 81.782 | +4.28% | +0.86% | 2.08x | 6.4 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1321 | 69.448 | 72.601 | +10.54% | -0.23% | 0.80x | 7.6 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | XBT/USD | 47508 | 57.721 | 63.570 | +1.23% | +0.20% | 0.32x | 0.0 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.77893 | 57.123 | 59.312 | +0.63% | +0.17% | 0.69x | 0.1 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 22.336 | 56.029 | 56.116 | +2.14% | +0.04% | 0.97x | 8.5 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SOL/USD | 57.74 | 54.256 | 59.632 | +0.79% | +0.19% | 0.37x | 1.7 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1460.91 | 54.060 | 60.817 | +0.84% | +0.20% | 0.23x | 0.1 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5826 | 51.863 | 54.224 | +0.94% | +0.15% | 0.69x | 1.7 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0477787 | 51.758 | 50.700 | +1.05% | +0.26% | 0.97x | 0.0 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TRX/USD | 0.26971 | 43.220 | 46.047 | +0.77% | -0.00% | 0.72x | 1.6 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.638e-06 | 39.004 | 42.584 | +1.08% | +0.19% | 0.55x | 5.5 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04687 | 38.569 | 38.986 | +0.51% | +0.13% | 0.89x | 2.1 | 2026-12-12T08:55:46.005700+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.782 | 747.66 | +0.86% | 2.08x |
| 2 | PONS/USD | 72.601 | 0.1321 | -0.23% | 0.80x |
| 3 | XBT/USD | 63.570 | 47508 | +0.20% | 0.32x |
| 4 | ETH/USD | 60.817 | 1460.91 | +0.20% | 0.23x |
| 5 | SOL/USD | 59.632 | 57.74 | +0.19% | 0.37x |
| 6 | XRP/USD | 59.312 | 0.77893 | +0.17% | 0.69x |
| 7 | VVV/USD | 56.116 | 22.336 | +0.04% | 0.97x |
| 8 | SUI/USD | 54.224 | 0.5826 | +0.15% | 0.69x |
| 9 | XDG/USD | 50.700 | 0.0477787 | +0.26% | 0.97x |
| 10 | TRX/USD | 46.047 | 0.26971 | -0.00% | 0.72x |
| 11 | PEPE/USD | 42.584 | 3.638e-06 | +0.19% | 0.55x |
| 12 | HBAR/USD | 38.986 | 0.04687 | +0.13% | 0.89x |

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

- Persisted scans: 3884; predictions: 36845; observations: 2350569.
- Matured sampled outcomes across 1/6/24/48h: 106564; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 798 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48954326087 · **Generation:** 3884 · **Legacy run:** 48954326087
**Main quote time:** 2026-12-12T08:55:54.576569+00:00 · **Legacy report time:** 2026-12-12T08:56:47.597642+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 747.66 | 96.88 | +0.86% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD | 0.1321 | 69.45 | -0.23% | 0.80x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 3 | XBT/USD | 47508 | 57.72 | +0.20% | 0.32x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD | 0.77893 | 57.12 | +0.17% | 0.69x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 22.336 | 56.03 | +0.04% | 0.97x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | SOL/USD | 57.74 | 54.26 | +0.19% | 0.37x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1460.91 | 54.06 | +0.20% | 0.23x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5826 | 51.86 | +0.15% | 0.69x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0477787 | 51.76 | +0.26% | 0.97x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | TRX/USD | 0.26971 | 43.22 | -0.00% | 0.72x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEPE/USD | 3.638e-06 | 39.00 | +0.19% | 0.55x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04687 | 38.57 | +0.13% | 0.89x | WEAK 39/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 747.2 | 100.00 | +0.86% | 2.08x | 23814 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 59.92 | 56.28 | +0.20% | 2.20x | 10695 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T15:54:08.695800+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46919312300
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5d5b634b8deaeac14081b1c721448da3f950d003 (atomic ledger/results publication)
**Ledger generation:** 2747 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02706 | 59.815 | 69.935 | +5.52% | -0.24% | 0.11x | 0.4 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | BILL/USD | 0.004499 | 57.004 | 55.011 | +5.51% | +0.02% | 1.19x | 29.0 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 44/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | QNT/USD | 147.57 | 51.826 | 58.181 | +2.91% | +0.19% | 0.27x | 2.7 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.07724 | 51.068 | 53.133 | +2.97% | +0.22% | 0.68x | 6.5 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | MON/USD | 0.0088 | 48.868 | 47.026 | +2.09% | +0.57% | 0.90x | 22.8 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | CAP/USD | 0.094742 | 48.697 | 38.883 | +1.05% | +1.35% | 1.31x | 6.0 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 7 | TRX/USD | 0.29232 | 45.234 | 48.541 | +1.40% | +0.11% | 0.62x | 1.0 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PNUT/USD | 0.02855 | 40.990 | 46.336 | +3.22% | -0.87% | 0.90x | 14.0 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.83 | 39.531 | 36.949 | +0.38% | -0.15% | 1.33x | 4.3 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CSPR/USD | 0.0017199 | 39.391 | 40.874 | +1.49% | -0.78% | 1.24x | 0.6 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3635.3 | 38.171 | 42.090 | +1.28% | +0.11% | 0.55x | 0.3 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | FARTCOIN/USD | 0.08396 | 34.327 | 30.121 | +0.36% | +0.04% | 1.40x | 10.7 | 2026-12-02T15:53:59.016376+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 69.935 | 0.02706 | -0.24% | 0.11x |
| 2 | QNT/USD | 58.181 | 147.57 | +0.19% | 0.27x |
| 3 | BILL/USD | 55.011 | 0.004499 | +0.02% | 1.19x |
| 4 | CC/USD | 53.133 | 0.07724 | +0.22% | 0.68x |
| 5 | TRX/USD | 48.541 | 0.29232 | +0.11% | 0.62x |
| 6 | MON/USD | 47.026 | 0.0088 | +0.57% | 0.90x |
| 7 | PNUT/USD | 46.336 | 0.02855 | -0.87% | 0.90x |
| 8 | XAUT/USD | 42.090 | 3635.3 | +0.11% | 0.55x |
| 9 | CSPR/USD | 40.874 | 0.0017199 | -0.78% | 1.24x |
| 10 | CAP/USD | 38.883 | 0.094742 | +1.35% | 1.31x |
| 11 | UNI/USD | 36.949 | 4.83 | -0.15% | 1.33x |
| 12 | FARTCOIN/USD | 30.121 | 0.08396 | +0.04% | 1.40x |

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

- Persisted scans: 2747; predictions: 25030; observations: 1665753.
- Matured sampled outcomes across 1/6/24/48h: 68782; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46919312300 · **Generation:** 2747 · **Legacy run:** 46919312300
**Main quote time:** 2026-12-02T15:54:08.695800+00:00 · **Legacy report time:** 2026-12-02T15:55:23.325722+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.02706 | 59.82 | -0.24% | 0.11x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 2 | BILL/USD ⭐ | 0.004499 | 57.00 | +0.02% | 1.19x | MODERATE 54/100 | EXTREME 86/100 | Do nothing |
| 3 | QNT/USD | 147.57 | 51.83 | +0.19% | 0.27x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.07724 | 51.07 | +0.22% | 0.68x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 5 | MON/USD | 0.0088 | 48.87 | +0.57% | 0.90x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 6 | CAP/USD | 0.094742 | 48.70 | +1.35% | 1.31x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 7 | TRX/USD | 0.29232 | 45.23 | +0.11% | 0.62x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | PNUT/USD | 0.02855 | 40.99 | -0.87% | 0.90x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 9 | UNI/USD | 4.83 | 39.53 | -0.15% | 1.33x | WEAK 40/100 | HIGH 66/100 | Watch |
| 10 | CSPR/USD | 0.0017199 | 39.39 | -0.78% | 1.24x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | XAUT/USD | 3635.3 | 38.17 | +0.11% | 0.55x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 12 | FARTCOIN/USD | 0.08396 | 34.33 | +0.04% | 1.40x | MODERATE 47/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004498 | 69.73 | +0.69% | 1.35x | 2123 | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 2 | VVV/USD | 25.019 | 56.14 | +0.56% | 3.61x | 4522 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1663.34 | 51.34 | +0.24% | 1.37x | 41980 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

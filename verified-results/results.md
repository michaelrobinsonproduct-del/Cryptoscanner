# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T20:52:02.967593+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50153445777
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5867f49cd13b6f6812922cc24c93b403010345f1 (atomic ledger/results publication)
**Ledger generation:** 4524 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.130094 | 112.560 | 97.195 | +8.00% | +0.07% | 8.62x | 5.6 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.61753 | 112.299 | 98.202 | +9.51% | -0.18% | 16.24x | 3.6 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1487.95 | 106.939 | 99.966 | +9.50% | -0.11% | 1.75x | 0.1 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.86 | 102.210 | 99.136 | +6.85% | -0.07% | 1.34x | 1.7 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 46042.8 | 99.702 | 87.806 | +4.69% | +0.04% | 2.17x | 0.0 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78874 | 98.458 | 99.112 | +7.64% | +0.45% | 0.71x | 1.8 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XMR/USD | 368.31 | 95.494 | 94.841 | +7.19% | -0.22% | 1.18x | 10.3 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5756 | 94.839 | 98.263 | +9.24% | +0.16% | 0.58x | 3.5 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10465 | 92.015 | 95.225 | +8.32% | -0.41% | 0.88x | 9.6 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.121147 | 91.513 | 97.810 | +6.81% | -0.21% | 0.48x | 4.4 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03541 | 91.406 | 93.549 | +8.92% | +0.08% | 0.74x | 2.8 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0472226 | 89.243 | 86.813 | +7.27% | +0.05% | 1.22x | 3.3 | 2026-12-17T20:51:55.256105+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1487.95 | -0.11% | 1.75x |
| 2 | SOL/USD | 99.136 | 57.86 | -0.07% | 1.34x |
| 3 | XRP/USD | 99.112 | 0.78874 | +0.45% | 0.71x |
| 4 | SUI/USD | 98.263 | 0.5756 | +0.16% | 0.58x |
| 5 | LINK/USD | 98.202 | 7.61753 | -0.18% | 16.24x |
| 6 | XLM/USD | 97.810 | 0.121147 | -0.21% | 0.48x |
| 7 | ADA/USD | 97.195 | 0.130094 | +0.07% | 8.62x |
| 8 | ALGO/USD | 95.225 | 0.10465 | -0.41% | 0.88x |
| 9 | XMR/USD | 94.841 | 368.31 | -0.22% | 1.18x |
| 10 | NIGHT/USD | 93.549 | 0.03541 | +0.08% | 0.74x |
| 11 | XBT/USD | 87.806 | 46042.8 | +0.04% | 2.17x |
| 12 | XDG/USD | 86.813 | 0.0472226 | +0.05% | 1.22x |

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

- Persisted scans: 4524; predictions: 44160; observations: 2734375.
- Matured sampled outcomes across 1/6/24/48h: 131166; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50153445777 · **Generation:** 4524 · **Legacy run:** 50153445777
**Main quote time:** 2026-12-17T20:52:02.967593+00:00 · **Legacy report time:** 2026-12-17T20:52:34.559796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.130094 | 112.56 | +0.07% | 8.62x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD | 7.61753 | 112.30 | -0.18% | 16.24x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1487.95 | 106.94 | -0.11% | 1.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.86 | 102.21 | -0.07% | 1.34x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 46042.8 | 99.70 | +0.04% | 2.17x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.78874 | 98.46 | +0.45% | 0.71x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 7 | XMR/USD | 368.31 | 95.49 | -0.22% | 1.18x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 8 | SUI/USD | 0.5756 | 94.84 | +0.16% | 0.58x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | ALGO/USD | 0.10465 | 92.02 | -0.41% | 0.88x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.121147 | 91.51 | -0.21% | 0.48x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 11 | NIGHT/USD | 0.03541 | 91.41 | +0.08% | 0.74x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0472226 | 89.24 | +0.05% | 1.22x | STRONG 80/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD | 0.06931 | 100.00 | +0.73% | 5.00x | 6819 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.130094 | 98.24 | +0.07% | 8.62x | 10803 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0472127 | 93.56 | +0.05% | 1.22x | 8541 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | DOT/USD | 0.586 | 89.31 | +0.52% | 1.50x | 13199 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ADA/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T14:27:10.317613+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51602621901
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a95e5e78959acba99a2e64966625e08ac3a4c026 (atomic ledger/results publication)
**Ledger generation:** 5281 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06107 | 97.739 | 76.030 | +10.96% | +1.34% | 2.92x | 19.6 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 754.47 | 97.629 | 94.583 | +6.01% | +0.71% | 0.95x | 4.9 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 48398.7 | 90.577 | 75.751 | +2.97% | -0.03% | 2.95x | 0.0 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002977 | 82.295 | 86.241 | +6.63% | +0.03% | 0.59x | 6.7 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 33.741 | 76.390 | 80.120 | +4.14% | -0.25% | 0.75x | 7.7 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1565.4 | 73.813 | 73.724 | +2.68% | +0.23% | 0.89x | 0.1 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 60.44 | 73.576 | 69.318 | +2.16% | -0.07% | 1.46x | 1.7 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 7.88886 | 72.978 | 56.431 | +2.31% | +0.31% | 12.64x | 3.3 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | CC/USD | 0.083 | 72.424 | 68.285 | +5.06% | +0.02% | 1.40x | 4.8 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79351 | 69.909 | 72.331 | +2.48% | -0.19% | 0.85x | 0.1 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1319 | 69.698 | 76.966 | +4.68% | -0.30% | 0.42x | 15.2 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | XLM/USD | 0.11783 | 69.312 | 57.096 | +2.27% | +0.12% | 2.16x | 3.4 | 2026-12-24T14:27:02.715597+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.583 | 754.47 | +0.71% | 0.95x |
| 2 | PUMP/USD | 86.241 | 0.002977 | +0.03% | 0.59x |
| 3 | VVV/USD | 80.120 | 33.741 | -0.25% | 0.75x |
| 4 | ENA/USD | 76.966 | 0.1319 | -0.30% | 0.42x |
| 5 | STRK/USD | 76.030 | 0.06107 | +1.34% | 2.92x |
| 6 | XBT/USD | 75.751 | 48398.7 | -0.03% | 2.95x |
| 7 | ETH/USD | 73.724 | 1565.4 | +0.23% | 0.89x |
| 8 | XRP/USD | 72.331 | 0.79351 | -0.19% | 0.85x |
| 9 | SOL/USD | 69.318 | 60.44 | -0.07% | 1.46x |
| 10 | CC/USD | 68.285 | 0.083 | +0.02% | 1.40x |
| 11 | XLM/USD | 57.096 | 0.11783 | +0.12% | 2.16x |
| 12 | LINK/USD | 56.431 | 7.88886 | +0.31% | 12.64x |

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

- Persisted scans: 5281; predictions: 51114; observations: 3189256.
- Matured sampled outcomes across 1/6/24/48h: 151187; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1115 (sampled only; not a success-rate estimate).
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

**Writer:** 51602621901 · **Generation:** 5281 · **Legacy run:** 51602621901
**Main quote time:** 2026-12-24T14:27:10.317613+00:00 · **Legacy report time:** 2026-12-24T14:27:33.632271+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06107 | 97.74 | +1.34% | 2.92x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 754.47 | 97.63 | +0.71% | 0.95x | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 48398.7 | 90.58 | -0.03% | 2.95x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002977 | 82.30 | +0.03% | 0.59x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 33.741 | 76.39 | -0.25% | 0.75x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1565.4 | 73.81 | +0.23% | 0.89x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 60.44 | 73.58 | -0.07% | 1.46x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 7.88886 | 72.98 | +0.31% | 12.64x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.083 | 72.42 | +0.02% | 1.40x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | XRP/USD | 0.79351 | 69.91 | -0.19% | 0.85x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | ENA/USD | 0.1319 | 69.70 | -0.30% | 0.42x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 12 | XLM/USD ⭐ | 0.11783 | 69.31 | +0.12% | 2.16x | STRONG 90/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06127 | 88.23 | +1.34% | 2.92x | 6085 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.11783 | 74.47 | +0.12% | 2.16x | 5892 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

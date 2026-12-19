# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T07:02:21.645060+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50456859030
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54b3cf47213e1ec50eb76e5d9841922af2782a3b (atomic ledger/results publication)
**Ledger generation:** 4658 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 175.6843 | 114.988 | 94.895 | +6.98% | +1.02% | 3.83x | 10.2 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 4.185e-06 | 103.428 | 87.352 | +5.71% | +0.22% | 13.28x | 9.6 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03983 | 95.477 | 96.273 | +11.01% | +1.56% | 0.14x | 2.5 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 43.34 | 95.004 | 78.826 | +3.73% | +0.44% | 2.40x | 4.6 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.79431 | 91.156 | 76.990 | +3.15% | +0.10% | 2.37x | 0.1 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 60.09 | 85.361 | 83.289 | +4.16% | -0.18% | 1.30x | 1.7 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0499144 | 80.062 | 75.698 | +4.23% | -0.05% | 1.46x | 1.1 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6142 | 79.109 | 81.343 | +4.00% | +0.03% | 0.76x | 3.3 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.121334 | 75.842 | 72.291 | +2.79% | +0.04% | 1.33x | 4.4 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4353 | 75.106 | 77.126 | +3.45% | -0.05% | 0.82x | 4.1 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 47010.5 | 70.984 | 75.061 | +2.87% | -0.01% | 0.60x | 0.0 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1564.57 | 70.944 | 77.296 | +3.30% | -0.14% | 0.44x | 1.6 | 2026-12-19T07:02:15.149310+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 96.273 | 0.03983 | +1.56% | 0.14x |
| 2 | TAO/USD | 94.895 | 175.6843 | +1.02% | 3.83x |
| 3 | PEPE/USD | 87.352 | 4.185e-06 | +0.22% | 13.28x |
| 4 | SOL/USD | 83.289 | 60.09 | -0.18% | 1.30x |
| 5 | SUI/USD | 81.343 | 0.6142 | +0.03% | 0.76x |
| 6 | LTC/USD | 78.826 | 43.34 | +0.44% | 2.40x |
| 7 | ETH/USD | 77.296 | 1564.57 | -0.14% | 0.44x |
| 8 | NEAR/USD | 77.126 | 2.4353 | -0.05% | 0.82x |
| 9 | XRP/USD | 76.990 | 0.79431 | +0.10% | 2.37x |
| 10 | XDG/USD | 75.698 | 0.0499144 | -0.05% | 1.46x |
| 11 | XBT/USD | 75.061 | 47010.5 | -0.01% | 0.60x |
| 12 | XLM/USD | 72.291 | 0.121334 | +0.04% | 1.33x |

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

- Persisted scans: 4658; predictions: 45760; observations: 2814855.
- Matured sampled outcomes across 1/6/24/48h: 135490; gap abstentions: 43651. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50456859030 · **Generation:** 4658 · **Legacy run:** 50456859030
**Main quote time:** 2026-12-19T07:02:21.645060+00:00 · **Legacy report time:** 2026-12-19T07:03:00.395242+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 175.6843 | 114.99 | +1.02% | 3.83x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 4.185e-06 | 103.43 | +0.22% | 13.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03983 | 95.48 | +1.56% | 0.14x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD ⭐ | 43.34 | 95.00 | +0.44% | 2.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.79431 | 91.16 | +0.10% | 2.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 60.09 | 85.36 | -0.18% | 1.30x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | XDG/USD | 0.0499144 | 80.06 | -0.05% | 1.46x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.6142 | 79.11 | +0.03% | 0.76x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.121334 | 75.84 | +0.04% | 1.33x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.4353 | 75.11 | -0.05% | 0.82x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 47010.5 | 70.98 | -0.01% | 0.60x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1564.57 | 70.94 | -0.14% | 0.44x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.185e-06 | 100.00 | +0.22% | 13.28x | 8806 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 175.6843 | 96.06 | +1.02% | 3.83x | 10643 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.79401 | 94.85 | +0.10% | 2.37x | 44791 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 43.35 | 94.78 | +0.44% | 2.40x | 16757 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, PEPE/USD, LTC/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

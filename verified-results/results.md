# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T18:22:30.612599+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50358229240
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcdf3f13c5f9f78074c1df339fad998598effe86 (atomic ledger/results publication)
**Ledger generation:** 4608 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3352 | 100.240 | 85.946 | +4.73% | -0.14% | 3.45x | 4.3 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.583 | 98.808 | 84.648 | +4.48% | +0.03% | 2.40x | 3.4 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.51 | 90.604 | 87.831 | +4.80% | +0.38% | 1.09x | 1.5 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1503.48 | 88.781 | 88.152 | +4.74% | +0.32% | 0.91x | 0.1 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 27.541 | 85.729 | 89.684 | +5.58% | +0.29% | 0.46x | 8.7 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.00867 | 82.986 | 90.667 | +8.78% | -0.57% | 0.52x | 11.5 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0473978 | 76.866 | 79.285 | +3.89% | +0.39% | 0.56x | 0.2 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 57.55 | 73.757 | 73.121 | +2.71% | +0.19% | 0.97x | 1.7 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.7378 | 73.381 | 81.806 | +3.87% | +0.19% | 0.06x | 0.6 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 45853.2 | 72.814 | 71.852 | +2.41% | +0.22% | 0.99x | 0.0 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.00272 | 71.084 | 78.726 | +7.94% | +0.07% | 0.20x | 7.4 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.0759 | 64.964 | 63.770 | +3.70% | +0.01% | 1.11x | 2.6 | 2026-12-18T18:22:21.993744+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.667 | 0.00867 | -0.57% | 0.52x |
| 2 | VVV/USD | 89.684 | 27.541 | +0.29% | 0.46x |
| 3 | ETH/USD | 88.152 | 1503.48 | +0.32% | 0.91x |
| 4 | HYPE/USD | 87.831 | 65.51 | +0.38% | 1.09x |
| 5 | NEAR/USD | 85.946 | 2.3352 | -0.14% | 3.45x |
| 6 | SUI/USD | 84.648 | 0.583 | +0.03% | 2.40x |
| 7 | LINK/USD | 81.806 | 7.7378 | +0.19% | 0.06x |
| 8 | XDG/USD | 79.285 | 0.0473978 | +0.39% | 0.56x |
| 9 | PUMP/USD | 78.726 | 0.00272 | +0.07% | 0.20x |
| 10 | SOL/USD | 73.121 | 57.55 | +0.19% | 0.97x |
| 11 | XBT/USD | 71.852 | 45853.2 | +0.22% | 0.99x |
| 12 | CC/USD | 63.770 | 0.0759 | +0.01% | 1.11x |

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

- Persisted scans: 4608; predictions: 45160; observations: 2784755.
- Matured sampled outcomes across 1/6/24/48h: 134700; gap abstentions: 42014. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50358229240 · **Generation:** 4608 · **Legacy run:** 50358229240
**Main quote time:** 2026-12-18T18:22:30.612599+00:00 · **Legacy report time:** 2026-12-18T18:23:08.573184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.3352 | 100.24 | -0.14% | 3.45x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.583 | 98.81 | +0.03% | 2.40x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 65.51 | 90.60 | +0.38% | 1.09x | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1503.48 | 88.78 | +0.32% | 0.91x | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 27.541 | 85.73 | +0.29% | 0.46x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.00867 | 82.99 | -0.57% | 0.52x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 7 | XDG/USD | 0.0473978 | 76.87 | +0.39% | 0.56x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 57.55 | 73.76 | +0.19% | 0.97x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.7378 | 73.38 | +0.19% | 0.06x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 45853.2 | 72.81 | +0.22% | 0.99x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | PUMP/USD | 0.00272 | 71.08 | +0.07% | 0.20x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.0759 | 64.96 | +0.01% | 1.11x | MODERATE 57/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.51 | 98.44 | +0.38% | 1.09x | 16351 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | AAVE/USD | 95.67 | 86.06 | +0.28% | 1.36x | 3726 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | QNT/USD | 120.41 | 82.04 | +0.15% | 1.87x | 4178 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

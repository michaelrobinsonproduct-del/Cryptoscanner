# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T17:46:21.626107+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50351787714
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2f0dc1e8bf4cfe0f417d2ce42673fad875adb50 (atomic ledger/results publication)
**Ledger generation:** 4606 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.7072 | 93.589 | 76.692 | +3.46% | +0.38% | 5.41x | 5.1 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0471153 | 92.871 | 75.174 | +3.27% | +0.87% | 2.33x | 0.0 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00871 | 90.882 | 92.002 | +9.28% | -0.57% | 1.17x | 11.5 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | VVV/USD | 27.555 | 87.295 | 90.965 | +5.63% | +0.50% | 0.38x | 6.9 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ETH/USD | 1494.97 | 87.172 | 84.002 | +4.15% | +0.88% | 0.88x | 0.1 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 164.1134 | 87.138 | 75.019 | +3.15% | +1.00% | 1.71x | 4.0 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5826 | 84.720 | 85.002 | +4.41% | +0.74% | 0.60x | 1.7 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.14 | 84.474 | 83.683 | +4.21% | +0.26% | 0.95x | 1.5 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002712 | 81.104 | 78.543 | +7.62% | +1.42% | 0.55x | 7.4 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 45609.2 | 79.325 | 68.037 | +1.86% | +0.84% | 1.71x | 0.0 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | NEAR/USD | 2.3253 | 78.069 | 83.475 | +4.28% | +0.48% | 0.22x | 3.0 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76484 | 70.029 | 57.910 | +0.46% | +0.65% | 1.88x | 0.7 | 2026-12-18T17:46:14.683086+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 92.002 | 0.00871 | -0.57% | 1.17x |
| 2 | VVV/USD | 90.965 | 27.555 | +0.50% | 0.38x |
| 3 | SUI/USD | 85.002 | 0.5826 | +0.74% | 0.60x |
| 4 | ETH/USD | 84.002 | 1494.97 | +0.88% | 0.88x |
| 5 | HYPE/USD | 83.683 | 65.14 | +0.26% | 0.95x |
| 6 | NEAR/USD | 83.475 | 2.3253 | +0.48% | 0.22x |
| 7 | PUMP/USD | 78.543 | 0.002712 | +1.42% | 0.55x |
| 8 | LINK/USD | 76.692 | 7.7072 | +0.38% | 5.41x |
| 9 | XDG/USD | 75.174 | 0.0471153 | +0.87% | 2.33x |
| 10 | TAO/USD | 75.019 | 164.1134 | +1.00% | 1.71x |
| 11 | XBT/USD | 68.037 | 45609.2 | +0.84% | 1.71x |
| 12 | XRP/USD | 57.910 | 0.76484 | +0.65% | 1.88x |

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

- Persisted scans: 4606; predictions: 45136; observations: 2783551.
- Matured sampled outcomes across 1/6/24/48h: 134664; gap abstentions: 41921. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50351787714 · **Generation:** 4606 · **Legacy run:** 50351787714
**Main quote time:** 2026-12-18T17:46:21.626107+00:00 · **Legacy report time:** 2026-12-18T17:46:46.337184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.7072 | 93.59 | +0.38% | 5.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0471153 | 92.87 | +0.87% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00871 | 90.88 | -0.57% | 1.17x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 4 | VVV/USD | 27.555 | 87.30 | +0.50% | 0.38x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 5 | ETH/USD | 1494.97 | 87.17 | +0.88% | 0.88x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD ⭐ | 164.1134 | 87.14 | +1.00% | 1.71x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5826 | 84.72 | +0.74% | 0.60x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 65.14 | 84.47 | +0.26% | 0.95x | STRONG 72/100 | HIGH 62/100 | Watch |
| 9 | PUMP/USD | 0.002712 | 81.10 | +1.42% | 0.55x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD ⭐ | 45609.2 | 79.32 | +0.84% | 1.71x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 11 | NEAR/USD | 2.3253 | 78.07 | +0.48% | 0.22x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.76484 | 70.03 | +0.65% | 1.88x | STRONG 80/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0471025 | 97.15 | +0.87% | 2.33x | 7964 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.71535 | 91.80 | +0.38% | 5.41x | 6326 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 164.2129 | 90.12 | +1.00% | 1.71x | 7865 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | QNT/USD | 120.15 | 83.30 | +0.48% | 2.18x | 4405 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 45613.4 | 79.79 | +0.84% | 1.71x | 179000 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD | 4.1333 | 78.25 | +0.57% | 1.52x | 5069 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD, XDG/USD, TAO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

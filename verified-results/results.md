# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T15:17:20.521674+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50323216110
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 17415174fd9ddcba7895dcf941fb89769abb2724 (atomic ledger/results publication)
**Ledger generation:** 4596 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 27.399 | 90.097 | 81.348 | +5.03% | -0.12% | 1.94x | 8.8 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.6743 | 87.870 | 70.664 | +3.02% | +0.44% | 3.31x | 7.6 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5716 | 87.069 | 70.310 | +2.44% | +0.35% | 4.42x | 3.5 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 64.17 | 83.554 | 72.810 | +2.66% | +0.77% | 1.69x | 1.6 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | MON/USD | 0.0083 | 78.852 | 69.095 | +4.14% | -0.48% | 2.22x | 24.1 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | VELO/USD | 0.001496 | 77.899 | 61.898 | +7.47% | +0.20% | 3.81x | 33.4 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002618 | 76.151 | 62.673 | +3.89% | -0.30% | 6.57x | 7.6 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2818 | 73.656 | 69.790 | +2.33% | +0.33% | 1.22x | 3.1 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1468.1 | 70.487 | 69.944 | +2.28% | +0.32% | 0.89x | 2.0 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0463266 | 69.017 | 62.461 | +1.54% | +0.43% | 1.44x | 0.0 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 44960.9 | 64.477 | 57.901 | +0.42% | +0.23% | 1.54x | 0.0 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.767e-06 | 61.672 | 46.008 | +0.45% | +0.13% | 17.94x | 5.3 | 2026-12-18T15:17:14.712996+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 81.348 | 27.399 | -0.12% | 1.94x |
| 2 | HYPE/USD | 72.810 | 64.17 | +0.77% | 1.69x |
| 3 | LINK/USD | 70.664 | 7.6743 | +0.44% | 3.31x |
| 4 | SUI/USD | 70.310 | 0.5716 | +0.35% | 4.42x |
| 5 | ETH/USD | 69.944 | 1468.1 | +0.32% | 0.89x |
| 6 | NEAR/USD | 69.790 | 2.2818 | +0.33% | 1.22x |
| 7 | MON/USD | 69.095 | 0.0083 | -0.48% | 2.22x |
| 8 | PUMP/USD | 62.673 | 0.002618 | -0.30% | 6.57x |
| 9 | XDG/USD | 62.461 | 0.0463266 | +0.43% | 1.44x |
| 10 | VELO/USD | 61.898 | 0.001496 | +0.20% | 3.81x |
| 11 | XBT/USD | 57.901 | 44960.9 | +0.23% | 1.54x |
| 12 | PEPE/USD | 46.008 | 3.767e-06 | +0.13% | 17.94x |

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

- Persisted scans: 4596; predictions: 45016; observations: 2777532.
- Matured sampled outcomes across 1/6/24/48h: 134561; gap abstentions: 41543. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50323216110 · **Generation:** 4596 · **Legacy run:** 50323216110
**Main quote time:** 2026-12-18T15:17:20.521674+00:00 · **Legacy report time:** 2026-12-18T15:17:48.565986+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 27.399 | 90.10 | -0.12% | 1.94x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD ⭐ | 7.6743 | 87.87 | +0.44% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5716 | 87.07 | +0.35% | 4.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 64.17 | 83.55 | +0.77% | 1.69x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | MON/USD | 0.0083 | 78.85 | -0.48% | 2.22x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 6 | VELO/USD ⭐ | 0.001496 | 77.90 | +0.20% | 3.81x | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 7 | PUMP/USD | 0.002618 | 76.15 | -0.30% | 6.57x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.2818 | 73.66 | +0.33% | 1.22x | STRONG 82/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1468.1 | 70.49 | +0.32% | 0.89x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0463266 | 69.02 | +0.43% | 1.44x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 44960.9 | 64.48 | +0.23% | 1.54x | STRONG 77/100 | HIGH 55/100 | Watch |
| 12 | PEPE/USD | 3.767e-06 | 61.67 | +0.13% | 17.94x | STRONG 76/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.66591 | 95.31 | +0.44% | 3.31x | 5905 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 64.17 | 85.81 | +0.77% | 1.69x | 16415 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5699 | 83.14 | +0.35% | 4.42x | 7467 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | VELO/USD ⭐ | 0.001496 | 80.77 | +0.20% | 3.81x | 7749 | STRONG 90/100 | VERY_HIGH 82/100 | Watch |
| 5 | INIT/USD | 0.2609 | 76.21 | +0.97% | 1.37x | 2912 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2791 | 73.38 | +0.33% | 1.22x | 15290 | STRONG 82/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0462327 | 68.99 | +0.43% | 1.44x | 8264 | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | UNI/USD | 4.0786 | 68.54 | +0.31% | 2.71x | 5503 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, SUI/USD, HYPE/USD, VELO/USD, NEAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:36:38.401569+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47628594921
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 176a2078913250837eaff8fa58f2d57bc5500088 (atomic ledger/results publication)
**Ledger generation:** 3220 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 269.15 | 94.785 | 96.656 | +8.73% | +0.59% | 0.52x | 6.7 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | INJ/USD | 5.035 | 90.988 | 75.391 | +3.20% | +0.12% | 3.07x | 4.0 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.875 | 88.445 | 67.350 | +2.06% | +1.22% | 3.75x | 4.2 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1394.44 | 86.283 | 89.293 | +5.01% | +0.30% | 0.55x | 1.6 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 59.07 | 83.110 | 84.500 | +4.46% | +0.39% | 0.67x | 3.4 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BNB/USD | 438.94 | 82.643 | 72.821 | +3.34% | +0.32% | 1.82x | 1.8 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | BCH/USD | 166.61 | 82.053 | 82.559 | +5.54% | +0.36% | 0.77x | 4.8 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8499 | 81.117 | 71.526 | +2.81% | +0.34% | 1.79x | 6.2 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 60.26 | 80.762 | 72.406 | +2.61% | +0.47% | 1.60x | 1.7 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | TAO/USD | 148.1252 | 80.064 | 71.488 | +2.77% | +0.19% | 1.76x | 5.9 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0458545 | 73.467 | 76.292 | +3.07% | +0.34% | 0.55x | 0.3 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.126e-06 | 72.708 | 74.629 | +3.99% | +0.42% | 0.60x | 9.6 | 2026-12-06T08:36:29.279608+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.656 | 269.15 | +0.59% | 0.52x |
| 2 | ETH/USD | 89.293 | 1394.44 | +0.30% | 0.55x |
| 3 | SOL/USD | 84.500 | 59.07 | +0.39% | 0.67x |
| 4 | BCH/USD | 82.559 | 166.61 | +0.36% | 0.77x |
| 5 | XDG/USD | 76.292 | 0.0458545 | +0.34% | 0.55x |
| 6 | INJ/USD | 75.391 | 5.035 | +0.12% | 3.07x |
| 7 | PEPE/USD | 74.629 | 3.126e-06 | +0.42% | 0.60x |
| 8 | BNB/USD | 72.821 | 438.94 | +0.32% | 1.82x |
| 9 | HYPE/USD | 72.406 | 60.26 | +0.47% | 1.60x |
| 10 | UNI/USD | 71.526 | 3.8499 | +0.34% | 1.79x |
| 11 | TAO/USD | 71.488 | 148.1252 | +0.19% | 1.76x |
| 12 | NEAR/USD | 67.350 | 2.875 | +1.22% | 3.75x |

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

- Persisted scans: 3220; predictions: 29601; observations: 1952886.
- Matured sampled outcomes across 1/6/24/48h: 82930; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 504 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47628594921 · **Generation:** 3220 · **Legacy run:** 47628594921
**Main quote time:** 2026-12-06T08:36:38.401569+00:00 · **Legacy report time:** 2026-12-06T08:37:09.261788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 269.15 | 94.78 | +0.59% | 0.52x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | INJ/USD ⭐ | 5.035 | 90.99 | +0.12% | 3.07x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.875 | 88.44 | +1.22% | 3.75x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1394.44 | 86.28 | +0.30% | 0.55x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 59.07 | 83.11 | +0.39% | 0.67x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 6 | BNB/USD ⭐ | 438.94 | 82.64 | +0.32% | 1.82x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | BCH/USD | 166.61 | 82.05 | +0.36% | 0.77x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD ⭐ | 3.8499 | 81.12 | +0.34% | 1.79x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD ⭐ | 60.26 | 80.76 | +0.47% | 1.60x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 10 | TAO/USD ⭐ | 148.1252 | 80.06 | +0.19% | 1.76x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0458545 | 73.47 | +0.34% | 0.55x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | PEPE/USD | 3.126e-06 | 72.71 | +0.42% | 0.60x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.024 | 92.04 | +0.12% | 3.07x | 22646 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | BNB/USD ⭐ | 438.94 | 89.42 | +0.32% | 1.82x | 13910 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 60.22 | 82.93 | +0.47% | 1.60x | 48826 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 148.1252 | 79.14 | +0.19% | 1.76x | 18890 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD ⭐ | 3.8481 | 78.35 | +0.34% | 1.79x | 20761 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | UAI/USD | 0.03167 | 76.39 | +1.37% | 1.09x | 8665 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** INJ/USD, BNB/USD, UNI/USD, HYPE/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

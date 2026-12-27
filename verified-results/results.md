# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T09:26:47.191884+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52087152170
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c90a8553914fd75e505bd433cd19da67ad701376 (atomic ledger/results publication)
**Ledger generation:** 5559 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10931 | 76.934 | 58.005 | +2.97% | +0.79% | 4.81x | 7.3 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.80774 | 74.495 | 58.142 | +0.46% | +0.27% | 3.89x | 0.1 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.7334 | 67.217 | 65.672 | +4.17% | +0.29% | 1.01x | 8.3 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 49838.9 | 61.197 | 62.669 | +1.10% | +0.21% | 0.75x | 0.0 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 60.54 | 60.618 | 61.417 | +1.03% | +0.10% | 0.87x | 1.7 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1600.46 | 59.815 | 64.503 | +1.42% | +0.08% | 0.49x | 0.8 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 813.65 | 53.615 | 61.629 | +1.25% | +0.05% | 0.17x | 4.2 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04691 | 53.274 | 36.563 | +0.80% | +0.34% | 3.65x | 2.1 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03906 | 52.552 | 51.802 | +1.88% | +0.21% | 0.97x | 2.6 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TRX/USD | 0.28707 | 51.577 | 35.872 | +0.48% | +0.14% | 2.61x | 1.3 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | BNB/USD | 470.12 | 50.691 | 36.735 | +0.75% | +0.14% | 2.32x | 2.3 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | BLESS/USD | 0.011059 | 48.334 | 56.755 | +10.65% | -3.08% | 1.70x | 38.6 | 2026-12-27T09:26:40.415300+00:00 | Not calibrated | WEAK 29/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 65.672 | 4.7334 | +0.29% | 1.01x |
| 2 | ETH/USD | 64.503 | 1600.46 | +0.08% | 0.49x |
| 3 | XBT/USD | 62.669 | 49838.9 | +0.21% | 0.75x |
| 4 | ZEC/USD | 61.629 | 813.65 | +0.05% | 0.17x |
| 5 | SOL/USD | 61.417 | 60.54 | +0.10% | 0.87x |
| 6 | XRP/USD | 58.142 | 0.80774 | +0.27% | 3.89x |
| 7 | ALGO/USD | 58.005 | 0.10931 | +0.79% | 4.81x |
| 8 | BLESS/USD | 56.755 | 0.011059 | -3.08% | 1.70x |
| 9 | NIGHT/USD | 51.802 | 0.03906 | +0.21% | 0.97x |
| 10 | BNB/USD | 36.735 | 470.12 | +0.14% | 2.32x |
| 11 | HBAR/USD | 36.563 | 0.04691 | +0.34% | 3.65x |
| 12 | TRX/USD | 35.872 | 0.28707 | +0.14% | 2.61x |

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

- Persisted scans: 5559; predictions: 53584; observations: 3356931.
- Matured sampled outcomes across 1/6/24/48h: 162418; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52087152170 · **Generation:** 5559 · **Legacy run:** 52087152170
**Main quote time:** 2026-12-27T09:26:47.191884+00:00 · **Legacy report time:** 2026-12-27T09:27:16.686270+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10931 | 76.93 | +0.79% | 4.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.80774 | 74.50 | +0.27% | 3.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.7334 | 67.22 | +0.29% | 1.01x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 49838.9 | 61.20 | +0.21% | 0.75x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 60.54 | 60.62 | +0.10% | 0.87x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1600.46 | 59.81 | +0.08% | 0.49x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 813.65 | 53.62 | +0.05% | 0.17x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | HBAR/USD | 0.04691 | 53.27 | +0.34% | 3.65x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | NIGHT/USD | 0.03906 | 52.55 | +0.21% | 0.97x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | TRX/USD ⭐ | 0.28707 | 51.58 | +0.14% | 2.61x | STRONG 81/100 | HIGH 60/100 | Watch |
| 11 | BNB/USD | 470.12 | 50.69 | +0.14% | 2.32x | STRONG 70/100 | HIGH 60/100 | Watch |
| 12 | BLESS/USD | 0.011059 | 48.33 | -3.08% | 1.70x | WEAK 29/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7191 | 77.80 | +0.29% | 1.01x | 4193 | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10914 | 72.57 | +0.79% | 4.81x | 4565 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80751 | 64.72 | +0.27% | 3.89x | 14282 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | TRX/USD ⭐ | 0.287086 | 49.75 | +0.14% | 2.61x | 3549 | STRONG 80/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ALGO/USD, XRP/USD, UNI/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T08:14:31.805256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49750450568
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ab4b0872e3a6ed2e3bbaeffb0f9ecaf40420a26c (atomic ledger/results publication)
**Ledger generation:** 4357 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.95 | 95.303 | 75.886 | +3.10% | +0.88% | 3.64x | 1.6 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.077 | 89.897 | 76.829 | +4.60% | +0.72% | 1.95x | 8.7 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 42.23 | 82.258 | 79.371 | +3.99% | -0.26% | 1.42x | 7.1 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 150.7998 | 78.931 | 81.947 | +4.42% | +0.34% | 0.53x | 8.1 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8198 | 76.581 | 73.342 | +8.15% | +0.89% | 0.88x | 11.0 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.539e-06 | 74.698 | 57.816 | +2.37% | +0.40% | 2.49x | 2.8 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | AVAX/USD | 5.636 | 73.706 | 56.211 | +2.66% | +0.50% | 3.59x | 1.8 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XBT/USD | 44367.8 | 65.141 | 57.032 | +0.29% | -0.18% | 1.90x | 0.0 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74338 | 64.391 | 57.750 | +0.40% | +0.03% | 1.65x | 0.1 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XMR/USD | 357.52 | 64.313 | 66.845 | +2.35% | -0.12% | 0.81x | 9.2 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TRX/USD | 0.282277 | 61.025 | 49.291 | +1.27% | +0.03% | 2.16x | 0.9 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 55.63 | 59.191 | 64.444 | +1.48% | +0.14% | 0.40x | 1.8 | 2026-12-16T08:14:25.684101+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 81.947 | 150.7998 | +0.34% | 0.53x |
| 2 | LTC/USD | 79.371 | 42.23 | -0.26% | 1.42x |
| 3 | VVV/USD | 76.829 | 24.077 | +0.72% | 1.95x |
| 4 | HYPE/USD | 75.886 | 63.95 | +0.88% | 3.64x |
| 5 | TRUMP/USD | 73.342 | 0.8198 | +0.89% | 0.88x |
| 6 | XMR/USD | 66.845 | 357.52 | -0.12% | 0.81x |
| 7 | SOL/USD | 64.444 | 55.63 | +0.14% | 0.40x |
| 8 | PEPE/USD | 57.816 | 3.539e-06 | +0.40% | 2.49x |
| 9 | XRP/USD | 57.750 | 0.74338 | +0.03% | 1.65x |
| 10 | XBT/USD | 57.032 | 44367.8 | -0.18% | 1.90x |
| 11 | AVAX/USD | 56.211 | 5.636 | +0.50% | 3.59x |
| 12 | TRX/USD | 49.291 | 0.282277 | +0.03% | 2.16x |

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

- Persisted scans: 4357; predictions: 42178; observations: 2634241.
- Matured sampled outcomes across 1/6/24/48h: 124037; gap abstentions: 39483. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49750450568 · **Generation:** 4357 · **Legacy run:** 49750450568
**Main quote time:** 2026-12-16T08:14:31.805256+00:00 · **Legacy report time:** 2026-12-16T08:15:00.952353+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.95 | 95.30 | +0.88% | 3.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.077 | 89.90 | +0.72% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 42.23 | 82.26 | -0.26% | 1.42x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 150.7998 | 78.93 | +0.34% | 0.53x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUMP/USD | 0.8198 | 76.58 | +0.89% | 0.88x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 6 | PEPE/USD | 3.539e-06 | 74.70 | +0.40% | 2.49x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | AVAX/USD ⭐ | 5.636 | 73.71 | +0.50% | 3.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD | 44367.8 | 65.14 | -0.18% | 1.90x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.74338 | 64.39 | +0.03% | 1.65x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | XMR/USD | 357.52 | 64.31 | -0.12% | 0.81x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | TRX/USD | 0.282277 | 61.03 | +0.03% | 2.16x | STRONG 76/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 55.63 | 59.19 | +0.14% | 0.40x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.92 | 92.96 | +0.88% | 3.64x | 16348 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.077 | 87.34 | +0.72% | 1.95x | 9883 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | AVAX/USD ⭐ | 5.636 | 79.95 | +0.50% | 3.59x | 3970 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, VVV/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

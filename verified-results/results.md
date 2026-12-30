# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:28:32.296164+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52686474414
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b9aac499e5a7b1fe3a0a8b412cb748862888f4f3 (atomic ledger/results publication)
**Ledger generation:** 5901 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 923.59 | 122.280 | 96.809 | +6.79% | +2.09% | 83.74x | 6.4 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09539 | 106.317 | 94.025 | +6.49% | +0.45% | 2.00x | 8.4 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04349 | 106.100 | 82.686 | +6.57% | +1.68% | 6.11x | 18.4 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.06379 | 96.905 | 87.809 | +8.71% | -0.40% | 2.11x | 9.4 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1573.56 | 92.198 | 71.997 | +2.43% | +1.04% | 5.05x | 0.1 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PENGU/USD | 0.003468 | 87.409 | 80.439 | +5.83% | +1.20% | 1.10x | 11.5 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 48612.3 | 81.890 | 63.580 | +1.23% | +0.66% | 5.72x | 0.0 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | UNI/USD | 4.5922 | 80.566 | 62.593 | +1.75% | +0.59% | 232.57x | 1.5 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | HYPE/USD | 65.78 | 80.429 | 64.286 | +1.54% | +0.23% | 4.93x | 3.0 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XRP/USD | 0.75802 | 80.400 | 62.778 | +1.12% | +0.52% | 32.52x | 0.1 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | SUI/USD | 0.557 | 77.431 | 58.178 | +1.57% | +0.85% | 31.97x | 1.8 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | LTC/USD | 39.76 | 74.127 | 56.724 | +0.94% | +0.48% | 2.58x | 2.5 | 2026-12-30T05:28:24.346438+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.809 | 923.59 | +2.09% | 83.74x |
| 2 | CC/USD | 94.025 | 0.09539 | +0.45% | 2.00x |
| 3 | STRK/USD | 87.809 | 0.06379 | -0.40% | 2.11x |
| 4 | NIGHT/USD | 82.686 | 0.04349 | +1.68% | 6.11x |
| 5 | PENGU/USD | 80.439 | 0.003468 | +1.20% | 1.10x |
| 6 | ETH/USD | 71.997 | 1573.56 | +1.04% | 5.05x |
| 7 | HYPE/USD | 64.286 | 65.78 | +0.23% | 4.93x |
| 8 | XBT/USD | 63.580 | 48612.3 | +0.66% | 5.72x |
| 9 | XRP/USD | 62.778 | 0.75802 | +0.52% | 32.52x |
| 10 | UNI/USD | 62.593 | 4.5922 | +0.59% | 232.57x |
| 11 | SUI/USD | 58.178 | 0.557 | +0.85% | 31.97x |
| 12 | LTC/USD | 56.724 | 39.76 | +0.48% | 2.58x |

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

- Persisted scans: 5901; predictions: 56842; observations: 3563680.
- Matured sampled outcomes across 1/6/24/48h: 173201; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52686474414 · **Generation:** 5901 · **Legacy run:** 52686474414
**Main quote time:** 2026-12-30T05:28:32.296164+00:00 · **Legacy report time:** 2026-12-30T05:29:04.758581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 923.59 | 122.28 | +2.09% | 83.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09539 | 106.32 | +0.45% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.04349 | 106.10 | +1.68% | 6.11x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | STRK/USD | 0.06379 | 96.90 | -0.40% | 2.11x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD ⭐ | 1573.56 | 92.20 | +1.04% | 5.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PENGU/USD ⭐ | 0.003468 | 87.41 | +1.20% | 1.10x | STRONG 84/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD ⭐ | 48612.3 | 81.89 | +0.66% | 5.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | UNI/USD | 4.5922 | 80.57 | +0.59% | 232.57x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | HYPE/USD ⭐ | 65.78 | 80.43 | +0.23% | 4.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XRP/USD ⭐ | 0.75802 | 80.40 | +0.52% | 32.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | SUI/USD | 0.557 | 77.43 | +0.85% | 31.97x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 12 | LTC/USD | 39.76 | 74.13 | +0.48% | 2.58x | STRONG 92/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 930 | 99.28 | +2.09% | 83.74x | 55078 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04343 | 93.19 | +1.68% | 6.11x | 25047 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1574.39 | 92.83 | +1.04% | 5.05x | 38666 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.09547 | 89.32 | +0.45% | 2.00x | 17411 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | PENGU/USD ⭐ | 0.003468 | 83.23 | +1.20% | 1.10x | 9617 | STRONG 87/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD ⭐ | 48650 | 77.61 | +0.66% | 5.72x | 126277 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TIA/USD | 0.2449 | 76.90 | +1.96% | 10.69x | 2260 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 8 | DOT/USD | 0.5308 | 76.08 | +1.11% | 10.58x | 7052 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 9 | XRP/USD ⭐ | 0.75897 | 75.75 | +0.52% | 32.52x | 21068 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 65.74 | 72.39 | +0.23% | 4.93x | 19680 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | ENSO/USD | 0.3271 | 67.96 | +1.14% | 1.48x | 2109 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, CC/USD, NIGHT/USD, ETH/USD, PENGU/USD, XBT/USD, HYPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

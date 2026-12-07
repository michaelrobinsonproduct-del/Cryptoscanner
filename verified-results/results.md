# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T02:16:04.808827+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47733677652
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4f69de8f0dd297df018463bb224a805d2c705f4d (atomic ledger/results publication)
**Ledger generation:** 3327 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 35.45 | 84.153 | 69.130 | +2.22% | +1.14% | 1.93x | 2.8 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47021.8 | 83.945 | 64.587 | +1.37% | +0.87% | 4.09x | 0.0 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.77982 | 83.707 | 63.959 | +1.38% | +0.95% | 5.40x | 1.4 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1456.36 | 82.621 | 64.738 | +1.79% | +0.58% | 8.37x | 5.6 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0494836 | 81.778 | 60.792 | +0.99% | +1.20% | 5.99x | 2.3 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PEPE/USD | 3.576e-06 | 80.297 | 65.564 | +1.91% | +0.96% | 1.99x | 5.6 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LINK/USD | 7.63659 | 78.520 | 58.466 | +1.21% | +1.01% | 7.21x | 10.1 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | XMR/USD | 300.79 | 77.317 | 60.843 | +0.86% | +0.29% | 2.63x | 0.3 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 61.59 | 77.015 | 58.413 | +0.72% | +0.72% | 8.78x | 3.2 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SUI/USD | 0.5906 | 75.815 | 57.234 | +0.68% | +0.72% | 2.67x | 5.1 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | HBAR/USD | 0.05032 | 66.913 | 58.192 | +0.88% | +1.05% | 1.35x | 6.0 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BNB/USD | 463.22 | 66.613 | 48.219 | +1.11% | +0.68% | 8.14x | 3.9 | 2026-12-07T02:15:57.186177+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 69.130 | 35.45 | +1.14% | 1.93x |
| 2 | PEPE/USD | 65.564 | 3.576e-06 | +0.96% | 1.99x |
| 3 | ETH/USD | 64.738 | 1456.36 | +0.58% | 8.37x |
| 4 | XBT/USD | 64.587 | 47021.8 | +0.87% | 4.09x |
| 5 | XRP/USD | 63.959 | 0.77982 | +0.95% | 5.40x |
| 6 | XMR/USD | 60.843 | 300.79 | +0.29% | 2.63x |
| 7 | XDG/USD | 60.792 | 0.0494836 | +1.20% | 5.99x |
| 8 | LINK/USD | 58.466 | 7.63659 | +1.01% | 7.21x |
| 9 | SOL/USD | 58.413 | 61.59 | +0.72% | 8.78x |
| 10 | HBAR/USD | 58.192 | 0.05032 | +1.05% | 1.35x |
| 11 | SUI/USD | 57.234 | 0.5906 | +0.72% | 2.67x |
| 12 | BNB/USD | 48.219 | 463.22 | +0.68% | 8.14x |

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

- Persisted scans: 3327; predictions: 30848; observations: 2017880.
- Matured sampled outcomes across 1/6/24/48h: 87080; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 600 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47733677652 · **Generation:** 3327 · **Legacy run:** 47733677652
**Main quote time:** 2026-12-07T02:16:04.808827+00:00 · **Legacy report time:** 2026-12-07T02:16:46.468582+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 35.45 | 84.15 | +1.14% | 1.93x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47021.8 | 83.94 | +0.87% | 4.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77982 | 83.71 | +0.95% | 5.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1456.36 | 82.62 | +0.58% | 8.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0494836 | 81.78 | +1.20% | 5.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.576e-06 | 80.30 | +0.96% | 1.99x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | LINK/USD ⭐ | 7.63659 | 78.52 | +1.01% | 7.21x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 8 | XMR/USD ⭐ | 300.79 | 77.32 | +0.29% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD ⭐ | 61.59 | 77.02 | +0.72% | 8.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | SUI/USD ⭐ | 0.5906 | 75.82 | +0.72% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | HBAR/USD | 0.05032 | 66.91 | +1.05% | 1.35x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | BNB/USD | 463.22 | 66.61 | +0.68% | 8.14x | STRONG 88/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 35.38 | 77.72 | +1.14% | 1.93x | 20852 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1453.38 | 76.49 | +0.58% | 8.37x | 59065 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77856 | 73.08 | +0.95% | 5.40x | 45500 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.562e-06 | 71.37 | +0.96% | 1.99x | 10769 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 46901.5 | 69.56 | +0.87% | 4.09x | 192875 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0494348 | 67.91 | +1.20% | 5.99x | 16066 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD ⭐ | 0.5898 | 63.98 | +0.72% | 2.67x | 11488 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 8 | LINK/USD ⭐ | 7.63659 | 63.53 | +1.01% | 7.21x | 13570 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD ⭐ | 61.52 | 62.92 | +0.72% | 8.78x | 54546 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | XMR/USD ⭐ | 302.47 | 61.47 | +0.29% | 2.63x | 13468 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 11 | XPL/USD | 0.02405 | 61.39 | +1.09% | 1.28x | 6121 | MODERATE 61/100 | HIGH 66/100 | Watch |
| 12 | BCH/USD | 183.22 | 60.90 | +1.00% | 62.00x | 5335 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, XBT/USD, XRP/USD, ETH/USD, XDG/USD, PEPE/USD, LINK/USD, XMR/USD, SOL/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

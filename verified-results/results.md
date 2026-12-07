# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:32:40.721965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47764164614
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 064502d9556f441a4c4d2e673c0cc45b1387ed00 (atomic ledger/results publication)
**Ledger generation:** 3353 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1492.09 | 98.226 | 84.198 | +4.29% | -0.08% | 2.44x | 1.7 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06057 | 89.915 | 72.252 | +3.64% | +0.64% | 2.45x | 16.5 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 48170.5 | 88.662 | 79.119 | +3.85% | -0.06% | 1.99x | 5.6 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 25.02 | 88.222 | 86.558 | +6.62% | +0.20% | 1.07x | 12.8 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.665e-06 | 82.926 | 84.754 | +4.45% | +0.58% | 0.53x | 2.7 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7937 | 77.160 | 76.729 | +3.19% | +0.31% | 0.89x | 1.1 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SUI/USD | 0.598 | 75.842 | 66.094 | +1.94% | +0.61% | 1.67x | 5.0 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0502226 | 74.108 | 68.911 | +2.50% | +0.26% | 1.39x | 7.2 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRX/USD | 0.265312 | 70.117 | 55.552 | +0.57% | -0.09% | 4.30x | 3.0 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XMR/USD | 307.15 | 62.054 | 66.963 | +2.99% | -0.19% | 0.60x | 17.9 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.69855 | 61.524 | 65.328 | +2.03% | +0.29% | 0.47x | 7.8 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 61.93 | 59.670 | 63.121 | +1.28% | +0.10% | 0.61x | 1.6 | 2026-12-07T06:32:33.066033+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.558 | 25.02 | +0.20% | 1.07x |
| 2 | PEPE/USD | 84.754 | 3.665e-06 | +0.58% | 0.53x |
| 3 | ETH/USD | 84.198 | 1492.09 | -0.08% | 2.44x |
| 4 | XBT/USD | 79.119 | 48170.5 | -0.06% | 1.99x |
| 5 | XRP/USD | 76.729 | 0.7937 | +0.31% | 0.89x |
| 6 | STRK/USD | 72.252 | 0.06057 | +0.64% | 2.45x |
| 7 | XDG/USD | 68.911 | 0.0502226 | +0.26% | 1.39x |
| 8 | XMR/USD | 66.963 | 307.15 | -0.19% | 0.60x |
| 9 | SUI/USD | 66.094 | 0.598 | +0.61% | 1.67x |
| 10 | LINK/USD | 65.328 | 7.69855 | +0.29% | 0.47x |
| 11 | SOL/USD | 63.121 | 61.93 | +0.10% | 0.61x |
| 12 | TRX/USD | 55.552 | 0.265312 | -0.09% | 4.30x |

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

- Persisted scans: 3353; predictions: 31160; observations: 2033688.
- Matured sampled outcomes across 1/6/24/48h: 88146; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47764164614 · **Generation:** 3353 · **Legacy run:** 47764164614
**Main quote time:** 2026-12-07T06:32:40.721965+00:00 · **Legacy report time:** 2026-12-07T06:33:11.062430+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1492.09 | 98.23 | -0.08% | 2.44x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06057 | 89.92 | +0.64% | 2.45x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XBT/USD | 48170.5 | 88.66 | -0.06% | 1.99x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD ⭐ | 25.02 | 88.22 | +0.20% | 1.07x | STRONG 84/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD | 3.665e-06 | 82.93 | +0.58% | 0.53x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD | 0.7937 | 77.16 | +0.31% | 0.89x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD ⭐ | 0.598 | 75.84 | +0.61% | 1.67x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD ⭐ | 0.0502226 | 74.11 | +0.26% | 1.39x | STRONG 92/100 | HIGH 55/100 | Watch |
| 9 | TRX/USD | 0.265312 | 70.12 | -0.09% | 4.30x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | XMR/USD | 307.15 | 62.05 | -0.19% | 0.60x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | LINK/USD | 7.69855 | 61.52 | +0.29% | 0.47x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 61.93 | 59.67 | +0.10% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.988 | 88.61 | +0.20% | 1.07x | 8358 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06048 | 86.59 | +0.64% | 2.45x | 25177 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0501619 | 79.82 | +0.26% | 1.39x | 15358 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | AKE/USD | 0.00051031 | 77.45 | +1.81% | 1.09x | 6867 | MODERATE 59/100 | EXTREME 89/100 | Do nothing |
| 5 | SUI/USD ⭐ | 0.5976 | 72.31 | +0.61% | 1.67x | 11413 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, VVV/USD, SUI/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

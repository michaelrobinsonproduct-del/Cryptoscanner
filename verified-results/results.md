# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T15:03:45.178642+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47848486719
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e4ab2b3abba6ba92b26e489dce6d6ef8a34c8015 (atomic ledger/results publication)
**Ledger generation:** 3403 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.693e-06 | 93.069 | 88.744 | +5.24% | +0.06% | 1.40x | 5.4 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 314.59 | 92.993 | 79.116 | +5.49% | -0.22% | 2.52x | 28.6 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | PONS/USD | 0.101 | 90.351 | 70.769 | +7.91% | +0.92% | 4.75x | 9.9 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.7894 | 88.169 | 72.496 | +2.63% | +0.13% | 2.74x | 1.8 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 47179.9 | 78.525 | 64.472 | +1.71% | -0.19% | 8.01x | 5.0 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1462.04 | 77.732 | 67.221 | +2.19% | -0.17% | 2.14x | 6.2 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XLM/USD | 0.123157 | 74.552 | 64.607 | +2.92% | +0.42% | 1.78x | 10.4 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | TRX/USD | 0.266131 | 74.388 | 59.356 | +0.88% | +0.01% | 2.74x | 3.6 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XPL/USD | 0.02553 | 69.711 | 70.380 | +9.01% | +1.31% | 0.28x | 19.6 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | SOL/USD | 61.57 | 68.849 | 57.370 | +0.69% | +0.16% | 2.07x | 4.9 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | A/USD | 0.05721 | 66.536 | 59.522 | +10.04% | +1.37% | 1.02x | 33.2 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | LTC/USD | 34.96 | 64.111 | 59.221 | +0.81% | -0.40% | 1.69x | 2.9 | 2026-12-07T15:03:38.423446+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 88.744 | 3.693e-06 | +0.06% | 1.40x |
| 2 | XMR/USD | 79.116 | 314.59 | -0.22% | 2.52x |
| 3 | XRP/USD | 72.496 | 0.7894 | +0.13% | 2.74x |
| 4 | PONS/USD | 70.769 | 0.101 | +0.92% | 4.75x |
| 5 | XPL/USD | 70.380 | 0.02553 | +1.31% | 0.28x |
| 6 | ETH/USD | 67.221 | 1462.04 | -0.17% | 2.14x |
| 7 | XLM/USD | 64.607 | 0.123157 | +0.42% | 1.78x |
| 8 | XBT/USD | 64.472 | 47179.9 | -0.19% | 8.01x |
| 9 | A/USD | 59.522 | 0.05721 | +1.37% | 1.02x |
| 10 | TRX/USD | 59.356 | 0.266131 | +0.01% | 2.74x |
| 11 | LTC/USD | 59.221 | 34.96 | -0.40% | 1.69x |
| 12 | SOL/USD | 57.370 | 61.57 | +0.16% | 2.07x |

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

- Persisted scans: 3403; predictions: 31760; observations: 2064078.
- Matured sampled outcomes across 1/6/24/48h: 90433; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 618 (sampled only; not a success-rate estimate).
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

**Writer:** 47848486719 · **Generation:** 3403 · **Legacy run:** 47848486719
**Main quote time:** 2026-12-07T15:03:45.178642+00:00 · **Legacy report time:** 2026-12-07T15:04:21.619106+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.693e-06 | 93.07 | +0.06% | 1.40x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 314.59 | 92.99 | -0.22% | 2.52x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 3 | PONS/USD ⭐ | 0.101 | 90.35 | +0.92% | 4.75x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.7894 | 88.17 | +0.13% | 2.74x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 47179.9 | 78.53 | -0.19% | 8.01x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1462.04 | 77.73 | -0.17% | 2.14x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | XLM/USD ⭐ | 0.123157 | 74.55 | +0.42% | 1.78x | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 8 | TRX/USD | 0.266131 | 74.39 | +0.01% | 2.74x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | XPL/USD | 0.02553 | 69.71 | +1.31% | 0.28x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 10 | SOL/USD | 61.57 | 68.85 | +0.16% | 2.07x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | A/USD ⭐ | 0.05721 | 66.54 | +1.37% | 1.02x | MODERATE 68/100 | EXTREME 86/100 | Do nothing |
| 12 | LTC/USD | 34.96 | 64.11 | -0.40% | 1.69x | MODERATE 52/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.685e-06 | 90.75 | +0.06% | 1.40x | 9414 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79019 | 85.04 | +0.13% | 2.74x | 45007 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD ⭐ | 0.123237 | 76.25 | +0.42% | 1.78x | 9188 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.101 | 75.24 | +0.92% | 4.75x | 1928 | STRONG 88/100 | VERY_HIGH 79/100 | Watch |
| 5 | A/USD ⭐ | 0.05716 | 61.81 | +1.37% | 1.02x | 1074 | MODERATE 61/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** PEPE/USD, PONS/USD, XRP/USD, XLM/USD, A/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

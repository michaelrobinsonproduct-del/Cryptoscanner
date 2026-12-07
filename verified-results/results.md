# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T15:13:21.280364+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47850576002
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 945bdc7c6027919015fdab0076fa1fb7d9baa810 (atomic ledger/results publication)
**Ledger generation:** 3404 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.679e-06 | 87.827 | 85.447 | +4.84% | +0.91% | 0.78x | 5.4 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XMR/USD | 315.57 | 86.519 | 84.596 | +5.81% | +1.18% | 0.60x | 22.2 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XBT/USD | 47227.8 | 86.375 | 66.669 | +1.82% | +0.94% | 2.80x | 2.1 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.78836 | 83.590 | 71.675 | +2.49% | +0.45% | 1.97x | 1.5 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XPL/USD | 0.02531 | 80.647 | 70.301 | +8.07% | +3.28% | 0.39x | 19.8 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | MODERATE 65/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | KAS/USD | 0.02728 | 79.805 | 59.298 | +4.56% | +1.57% | 2.26x | 25.7 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 7 | VVV/USD | 23.792 | 76.990 | 54.587 | +1.39% | +1.48% | 2.77x | 9.2 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XLM/USD | 0.122792 | 74.932 | 64.148 | +2.62% | +0.51% | 1.82x | 7.1 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | BCH/USD | 185.92 | 74.397 | 57.143 | +3.07% | +0.45% | 7.18x | 10.8 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | ADA/USD | 0.130513 | 70.084 | 57.681 | +1.26% | +0.70% | 1.89x | 12.3 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Consider small entry | WATCH |
| 11 | LTC/USD | 34.88 | 69.539 | 56.172 | +0.58% | +0.58% | 2.05x | 5.7 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04572 | 68.323 | 47.660 | +0.75% | +1.13% | 2.96x | 2.2 | 2026-12-07T15:13:12.151387+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 85.447 | 3.679e-06 | +0.91% | 0.78x |
| 2 | XMR/USD | 84.596 | 315.57 | +1.18% | 0.60x |
| 3 | XRP/USD | 71.675 | 0.78836 | +0.45% | 1.97x |
| 4 | XPL/USD | 70.301 | 0.02531 | +3.28% | 0.39x |
| 5 | XBT/USD | 66.669 | 47227.8 | +0.94% | 2.80x |
| 6 | XLM/USD | 64.148 | 0.122792 | +0.51% | 1.82x |
| 7 | KAS/USD | 59.298 | 0.02728 | +1.57% | 2.26x |
| 8 | ADA/USD | 57.681 | 0.130513 | +0.70% | 1.89x |
| 9 | BCH/USD | 57.143 | 185.92 | +0.45% | 7.18x |
| 10 | LTC/USD | 56.172 | 34.88 | +0.58% | 2.05x |
| 11 | VVV/USD | 54.587 | 23.792 | +1.48% | 2.77x |
| 12 | NIGHT/USD | 47.660 | 0.04572 | +1.13% | 2.96x |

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

- Persisted scans: 3404; predictions: 31772; observations: 2064676.
- Matured sampled outcomes across 1/6/24/48h: 90481; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 619 (sampled only; not a success-rate estimate).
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

**Writer:** 47850576002 · **Generation:** 3404 · **Legacy run:** 47850576002
**Main quote time:** 2026-12-07T15:13:21.280364+00:00 · **Legacy report time:** 2026-12-07T15:13:57.545475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.679e-06 | 87.83 | +0.91% | 0.78x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD | 315.57 | 86.52 | +1.18% | 0.60x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 3 | XBT/USD ⭐ | 47227.8 | 86.37 | +0.94% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78836 | 83.59 | +0.45% | 1.97x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XPL/USD | 0.02531 | 80.65 | +3.28% | 0.39x | MODERATE 65/100 | EXTREME 91/100 | Do nothing |
| 6 | KAS/USD ⭐ | 0.02728 | 79.81 | +1.57% | 2.26x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 7 | VVV/USD | 23.792 | 76.99 | +1.48% | 2.77x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | XLM/USD ⭐ | 0.122792 | 74.93 | +0.51% | 1.82x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | BCH/USD ⭐ | 185.92 | 74.40 | +0.45% | 7.18x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 10 | ADA/USD ⭐ | 0.130513 | 70.08 | +0.70% | 1.89x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 11 | LTC/USD | 34.88 | 69.54 | +0.58% | 2.05x | STRONG 90/100 | HIGH 55/100 | Watch |
| 12 | NIGHT/USD | 0.04572 | 68.32 | +1.13% | 2.96x | STRONG 89/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7888 | 87.54 | +0.45% | 1.97x | 45415 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02131 | 86.43 | +4.34% | 2.05x | 5357 | STRONG 83/100 | EXTREME 87/100 | Do nothing |
| 3 | KAS/USD ⭐ | 0.02728 | 85.92 | +1.57% | 2.26x | 7341 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.122543 | 78.59 | +0.51% | 1.82x | 9159 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | BCH/USD ⭐ | 186.01 | 78.55 | +0.45% | 7.18x | 3957 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 47273.9 | 76.15 | +0.94% | 2.80x | 176047 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ADA/USD ⭐ | 0.130659 | 63.72 | +0.70% | 1.89x | 10579 | STRONG 87/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, XRP/USD, KAS/USD, XLM/USD, BCH/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

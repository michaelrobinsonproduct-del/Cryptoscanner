# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:42:27.063151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47765505278
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4be3746cdb6cf1250b6a61996350cad3a108ccda (atomic ledger/results publication)
**Ledger generation:** 3354 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1497.05 | 103.250 | 86.728 | +4.64% | +0.30% | 6.57x | 1.5 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.639e-06 | 95.819 | 78.191 | +3.70% | +0.53% | 2.55x | 5.5 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.873 | 95.116 | 84.665 | +6.00% | +0.11% | 1.99x | 10.4 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 48282.2 | 91.012 | 83.587 | +4.09% | +0.28% | 1.60x | 0.1 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0502477 | 89.622 | 72.015 | +2.55% | +0.52% | 6.81x | 1.7 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.7942 | 84.114 | 77.688 | +3.25% | +0.56% | 1.36x | 0.1 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06041 | 82.329 | 69.494 | +3.37% | -0.43% | 2.50x | 18.2 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TRX/USD | 0.265637 | 72.954 | 57.153 | +0.69% | +0.16% | 3.41x | 2.1 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 35.29 | 70.256 | 64.481 | +1.76% | +0.23% | 1.46x | 5.7 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 62.04 | 69.982 | 64.382 | +1.46% | +0.26% | 1.43x | 1.6 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | QNT/USD | 120.5 | 69.057 | 52.558 | +0.40% | +0.30% | 2.66x | 5.8 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5991 | 68.459 | 68.248 | +2.13% | +0.49% | 0.78x | 3.3 | 2026-12-07T06:42:20.667888+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.728 | 1497.05 | +0.30% | 6.57x |
| 2 | VVV/USD | 84.665 | 24.873 | +0.11% | 1.99x |
| 3 | XBT/USD | 83.587 | 48282.2 | +0.28% | 1.60x |
| 4 | PEPE/USD | 78.191 | 3.639e-06 | +0.53% | 2.55x |
| 5 | XRP/USD | 77.688 | 0.7942 | +0.56% | 1.36x |
| 6 | XDG/USD | 72.015 | 0.0502477 | +0.52% | 6.81x |
| 7 | STRK/USD | 69.494 | 0.06041 | -0.43% | 2.50x |
| 8 | SUI/USD | 68.248 | 0.5991 | +0.49% | 0.78x |
| 9 | LTC/USD | 64.481 | 35.29 | +0.23% | 1.46x |
| 10 | SOL/USD | 64.382 | 62.04 | +0.26% | 1.43x |
| 11 | TRX/USD | 57.153 | 0.265637 | +0.16% | 3.41x |
| 12 | QNT/USD | 52.558 | 120.5 | +0.30% | 2.66x |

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

- Persisted scans: 3354; predictions: 31172; observations: 2034296.
- Matured sampled outcomes across 1/6/24/48h: 88182; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47765505278 · **Generation:** 3354 · **Legacy run:** 47765505278
**Main quote time:** 2026-12-07T06:42:27.063151+00:00 · **Legacy report time:** 2026-12-07T06:42:55.022052+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1497.05 | 103.25 | +0.30% | 6.57x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.639e-06 | 95.82 | +0.53% | 2.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 24.873 | 95.12 | +0.11% | 1.99x | STRONG 88/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 48282.2 | 91.01 | +0.28% | 1.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0502477 | 89.62 | +0.52% | 6.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.7942 | 84.11 | +0.56% | 1.36x | STRONG 97/100 | HIGH 55/100 | Watch |
| 7 | STRK/USD | 0.06041 | 82.33 | -0.43% | 2.50x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 8 | TRX/USD | 0.265637 | 72.95 | +0.16% | 3.41x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD ⭐ | 35.29 | 70.26 | +0.23% | 1.46x | STRONG 90/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 62.04 | 69.98 | +0.26% | 1.43x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | QNT/USD | 120.5 | 69.06 | +0.30% | 2.66x | STRONG 90/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5991 | 68.46 | +0.49% | 0.78x | MODERATE 64/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1496.37 | 100.00 | +0.30% | 6.57x | 55705 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.646e-06 | 100.00 | +0.53% | 2.55x | 11009 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 48269.8 | 100.00 | +0.28% | 1.60x | 192437 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.79462 | 94.54 | +0.56% | 1.36x | 45745 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0503199 | 85.24 | +0.52% | 6.81x | 15366 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | VVV/USD ⭐ | 24.962 | 85.08 | +0.11% | 1.99x | 8418 | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD ⭐ | 35.36 | 72.41 | +0.23% | 1.46x | 22205 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, PEPE/USD, VVV/USD, XBT/USD, XDG/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

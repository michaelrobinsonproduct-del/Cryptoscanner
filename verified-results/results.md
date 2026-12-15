# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T03:38:03.713947+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49456093435
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c00659b45f79430532572b47ea8c3e6572c2135 (atomic ledger/results publication)
**Ledger generation:** 4199 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRAC/USD | 0.2141 | 84.710 | 67.250 | +5.89% | +0.70% | 2.40x | 9.3 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | STRONG 97/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ICNT/USD | 0.4506 | 69.480 | 52.352 | +3.30% | +0.43% | 9.27x | 15.6 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03462 | 68.420 | 50.224 | +0.61% | +0.64% | 2.76x | 2.9 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 355.74 | 65.785 | 51.408 | +0.71% | +0.78% | 2.05x | 17.2 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SAPIEN/USD | 0.03991 | 61.272 | 58.137 | +3.88% | -0.52% | 1.57x | 2.5 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 6 | QNT/USD | 112.19 | 60.046 | 45.447 | +0.90% | -0.08% | 2.94x | 7.1 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MON/USD | 0.00755 | 55.743 | 62.621 | +3.85% | -0.78% | 0.70x | 13.2 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0998 | 55.539 | 40.036 | +0.30% | +0.10% | 5.19x | 10.0 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09232 | 43.804 | 47.452 | +1.45% | -0.17% | 0.72x | 13.0 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | BILL/USD | 0.003541 | 42.168 | 34.873 | +1.20% | +0.63% | 1.42x | 8.5 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2282 | 33.567 | 38.167 | +1.15% | +0.35% | 0.36x | 4.4 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | CC/USD | 0.07017 | 30.242 | 37.167 | +0.31% | +0.16% | 0.23x | 2.8 | 2026-12-15T03:37:56.964385+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRAC/USD | 67.250 | 0.2141 | +0.70% | 2.40x |
| 2 | MON/USD | 62.621 | 0.00755 | -0.78% | 0.70x |
| 3 | SAPIEN/USD | 58.137 | 0.03991 | -0.52% | 1.57x |
| 4 | ICNT/USD | 52.352 | 0.4506 | +0.43% | 9.27x |
| 5 | XMR/USD | 51.408 | 355.74 | +0.78% | 2.05x |
| 6 | NIGHT/USD | 50.224 | 0.03462 | +0.64% | 2.76x |
| 7 | ALGO/USD | 47.452 | 0.09232 | -0.17% | 0.72x |
| 8 | QNT/USD | 45.447 | 112.19 | -0.08% | 2.94x |
| 9 | ENA/USD | 40.036 | 0.0998 | +0.10% | 5.19x |
| 10 | TIA/USD | 38.167 | 0.2282 | +0.35% | 0.36x |
| 11 | CC/USD | 37.167 | 0.07017 | +0.16% | 0.23x |
| 12 | BILL/USD | 34.873 | 0.003541 | +0.63% | 1.42x |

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

- Persisted scans: 4199; predictions: 40331; observations: 2540144.
- Matured sampled outcomes across 1/6/24/48h: 120393; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 978 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49456093435 · **Generation:** 4199 · **Legacy run:** 49456093435
**Main quote time:** 2026-12-15T03:38:03.713947+00:00 · **Legacy report time:** 2026-12-15T03:38:33.972379+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRAC/USD ⭐ | 0.2141 | 84.71 | +0.70% | 2.40x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.4506 | 69.48 | +0.43% | 9.27x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03462 | 68.42 | +0.64% | 2.76x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 355.74 | 65.78 | +0.78% | 2.05x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 5 | SAPIEN/USD | 0.03991 | 61.27 | -0.52% | 1.57x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 6 | QNT/USD | 112.19 | 60.05 | -0.08% | 2.94x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | MON/USD | 0.00755 | 55.74 | -0.78% | 0.70x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | ENA/USD | 0.0998 | 55.54 | +0.10% | 5.19x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | ALGO/USD | 0.09232 | 43.80 | -0.17% | 0.72x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | BILL/USD | 0.003541 | 42.17 | +0.63% | 1.42x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 11 | TIA/USD | 0.2282 | 33.57 | +0.35% | 0.36x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 12 | CC/USD | 0.07017 | 30.24 | +0.16% | 0.23x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRAC/USD ⭐ | 0.2136 | 72.60 | +0.70% | 2.40x | 1978 | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 2 | ICNT/USD ⭐ | 0.4496 | 72.35 | +0.43% | 9.27x | 6821 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03463 | 58.31 | +0.64% | 2.76x | 20022 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 355.74 | 52.10 | +0.78% | 2.05x | 10626 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRAC/USD, ICNT/USD, NIGHT/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

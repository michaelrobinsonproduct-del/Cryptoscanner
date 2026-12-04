# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T18:25:12.879646+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47396502326
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9fc255191698a7802a78e1a765d2f71e989675a9 (atomic ledger/results publication)
**Ledger generation:** 3029 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02572 | 89.287 | 78.696 | +7.17% | +0.08% | 2.02x | 15.6 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.8516 | 86.571 | 65.447 | +11.21% | +1.22% | 25.67x | 25.6 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09467 | 68.782 | 56.514 | +0.74% | -0.55% | 3.71x | 7.4 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ARB/USD | 0.1225 | 67.608 | 48.081 | +2.08% | +0.91% | 5.41x | 16.3 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PAXG/USD | 3730.18 | 66.728 | 52.354 | +0.58% | -0.13% | 8.88x | 1.5 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | MEGA/USD | 0.03806 | 60.368 | 42.726 | +3.34% | +0.53% | 2.76x | 23.7 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XPL/USD | 0.04621 | 56.895 | 36.205 | +1.09% | +1.14% | 4.39x | 8.7 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1368 | 54.007 | 33.837 | +1.33% | +1.03% | 6.76x | 14.7 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XAUT/USD | 3735 | 53.194 | 48.804 | +0.75% | -0.09% | 1.48x | 0.3 | 2026-12-04T18:25:09.285965+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 78.696 | 0.02572 | +0.08% | 2.02x |
| 2 | PIEVERSE/USD | 65.447 | 2.8516 | +1.22% | 25.67x |
| 3 | ALGO/USD | 56.514 | 0.09467 | -0.55% | 3.71x |
| 4 | PAXG/USD | 52.354 | 3730.18 | -0.13% | 8.88x |
| 5 | XAUT/USD | 48.804 | 3735 | -0.09% | 1.48x |
| 6 | ARB/USD | 48.081 | 0.1225 | +0.91% | 5.41x |
| 7 | MEGA/USD | 42.726 | 0.03806 | +0.53% | 2.76x |
| 8 | XPL/USD | 36.205 | 0.04621 | +1.14% | 4.39x |
| 9 | WIF/USD | 33.837 | 0.1368 | +1.03% | 6.76x |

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

- Persisted scans: 3029; predictions: 27575; observations: 1837159.
- Matured sampled outcomes across 1/6/24/48h: 76017; gap abstentions: 30306. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47396502326 · **Generation:** 3029 · **Legacy run:** 47396502326
**Main quote time:** 2026-12-04T18:25:12.879646+00:00 · **Legacy report time:** 2026-12-04T18:25:42.327824+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02572 | 89.29 | +0.08% | 2.02x | STRONG 95/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.8516 | 86.57 | +1.22% | 25.67x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD | 0.09467 | 68.78 | -0.55% | 3.71x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | ARB/USD ⭐ | 0.1225 | 67.61 | +0.91% | 5.41x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 5 | PAXG/USD | 3730.18 | 66.73 | -0.13% | 8.88x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | MEGA/USD ⭐ | 0.03806 | 60.37 | +0.53% | 2.76x | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 7 | XPL/USD ⭐ | 0.04621 | 56.90 | +1.14% | 4.39x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 8 | WIF/USD ⭐ | 0.1368 | 54.01 | +1.03% | 6.76x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 9 | XAUT/USD | 3735 | 53.19 | -0.09% | 1.48x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02572 | 81.21 | +0.08% | 2.02x | 7959 | STRONG 91/100 | HIGH 61/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.8516 | 78.97 | +1.22% | 25.67x | 2080 | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 3 | ARB/USD ⭐ | 0.1228 | 67.73 | +0.91% | 5.41x | 3036 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 4 | MEGA/USD ⭐ | 0.03806 | 60.36 | +0.53% | 2.76x | 1312 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 5 | XPL/USD ⭐ | 0.04621 | 48.27 | +1.14% | 4.39x | 5446 | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 6 | WIF/USD ⭐ | 0.1368 | 45.35 | +1.03% | 6.76x | 2057 | STRONG 83/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XDC/USD, PIEVERSE/USD, ARB/USD, MEGA/USD, XPL/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

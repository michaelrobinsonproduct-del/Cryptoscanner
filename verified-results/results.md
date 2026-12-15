# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T07:43:33.793611+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49489947709
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3d508deddb94a153e164c4de64dd165e31d088b3 (atomic ledger/results publication)
**Ledger generation:** 4223 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.4531 | 73.738 | 50.088 | +3.87% | +3.97% | 1.38x | 28.8 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | SAPIEN/USD | 0.04161 | 68.747 | 74.572 | +8.30% | -1.21% | 1.02x | 4.8 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00775 | 66.819 | 73.218 | +6.60% | -0.39% | 0.55x | 25.8 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | QNT/USD | 114.36 | 58.527 | 60.972 | +2.85% | -0.97% | 1.24x | 5.2 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PAXG/USD | 3687.67 | 53.469 | 45.400 | +1.23% | -0.06% | 1.84x | 0.3 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 6 | INJ/USD | 4.724 | 51.605 | 53.121 | +2.18% | -0.38% | 1.04x | 6.4 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XAUT/USD | 3687.2 | 50.249 | 40.622 | +1.10% | -0.06% | 1.99x | 0.3 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09278 | 44.260 | 55.983 | +1.96% | -0.48% | 0.07x | 7.5 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07058 | 36.144 | 40.551 | +0.90% | -0.31% | 0.71x | 5.7 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SYN/USD | 0.0738 | 35.094 | 38.448 | +2.93% | +0.69% | 0.32x | 27.1 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | TRUST/USD | 0.08201 | 31.916 | 31.786 | +0.85% | -0.40% | 1.21x | 13.4 | 2026-12-15T07:43:27.565472+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SAPIEN/USD | 74.572 | 0.04161 | -1.21% | 1.02x |
| 2 | MON/USD | 73.218 | 0.00775 | -0.39% | 0.55x |
| 3 | QNT/USD | 60.972 | 114.36 | -0.97% | 1.24x |
| 4 | ALGO/USD | 55.983 | 0.09278 | -0.48% | 0.07x |
| 5 | INJ/USD | 53.121 | 4.724 | -0.38% | 1.04x |
| 6 | ICNT/USD | 50.088 | 0.4531 | +3.97% | 1.38x |
| 7 | PAXG/USD | 45.400 | 3687.67 | -0.06% | 1.84x |
| 8 | XAUT/USD | 40.622 | 3687.2 | -0.06% | 1.99x |
| 9 | CC/USD | 40.551 | 0.07058 | -0.31% | 0.71x |
| 10 | SYN/USD | 38.448 | 0.0738 | +0.69% | 0.32x |
| 11 | TRUST/USD | 31.786 | 0.08201 | -0.40% | 1.21x |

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

- Persisted scans: 4223; predictions: 40592; observations: 2554592.
- Matured sampled outcomes across 1/6/24/48h: 121238; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49489947709 · **Generation:** 4223 · **Legacy run:** 49489947709
**Main quote time:** 2026-12-15T07:43:33.793611+00:00 · **Legacy report time:** 2026-12-15T07:43:57.443701+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.4531 | 73.74 | +3.97% | 1.38x | STRONG 82/100 | VERY_HIGH 77/100 | Watch |
| 2 | SAPIEN/USD | 0.04161 | 68.75 | -1.21% | 1.02x | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | MON/USD | 0.00775 | 66.82 | -0.39% | 0.55x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 4 | QNT/USD | 114.36 | 58.53 | -0.97% | 1.24x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | PAXG/USD | 3687.67 | 53.47 | -0.06% | 1.84x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 6 | INJ/USD | 4.724 | 51.61 | -0.38% | 1.04x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | XAUT/USD | 3687.2 | 50.25 | -0.06% | 1.99x | MODERATE 45/100 | HIGH 66/100 | Watch |
| 8 | ALGO/USD | 0.09278 | 44.26 | -0.48% | 0.07x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CC/USD | 0.07058 | 36.14 | -0.31% | 0.71x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SYN/USD | 0.0738 | 35.09 | +0.69% | 0.32x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 11 | TRUST/USD | 0.08201 | 31.92 | -0.40% | 1.21x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.4531 | 82.42 | +3.97% | 1.38x | 6917 | STRONG 86/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** ICNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

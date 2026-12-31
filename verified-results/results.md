# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T09:50:23.038587+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52941996004
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5a16f7fca8e235c228a2587428eaa2c13b2730f5 (atomic ledger/results publication)
**Ledger generation:** 6039 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1046.14 | 98.575 | 97.659 | +7.47% | +0.03% | 1.08x | 4.7 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CC/USD | 0.10342 | 97.413 | 98.316 | +6.26% | +0.45% | 0.69x | 1.0 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07885 | 96.940 | 96.190 | +7.15% | +1.52% | 0.32x | 7.6 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DASH/USD | 35.799 | 90.516 | 81.756 | +4.63% | -0.11% | 1.93x | 8.7 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 41.36 | 90.435 | 74.708 | +2.99% | +0.15% | 2.52x | 2.4 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.56 | 90.350 | 90.143 | +5.12% | +0.19% | 0.93x | 1.4 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.6432 | 82.243 | 77.810 | +3.69% | +0.79% | 1.05x | 6.1 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0478804 | 81.806 | 66.064 | +1.81% | +0.15% | 2.91x | 0.6 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129223 | 79.883 | 66.197 | +2.14% | +0.27% | 2.23x | 1.7 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XBT/USD | 50810.2 | 72.791 | 67.081 | +1.73% | -0.03% | 1.59x | 0.0 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.014 | 71.287 | 69.979 | +10.72% | +0.72% | 0.77x | 14.8 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75868 | 69.472 | 56.651 | +0.28% | +0.16% | 2.20x | 0.7 | 2026-12-31T09:50:16.384320+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.316 | 0.10342 | +0.45% | 0.69x |
| 2 | ZEC/USD | 97.659 | 1046.14 | +0.03% | 1.08x |
| 3 | STRK/USD | 96.190 | 0.07885 | +1.52% | 0.32x |
| 4 | HYPE/USD | 90.143 | 69.56 | +0.19% | 0.93x |
| 5 | DASH/USD | 81.756 | 35.799 | -0.11% | 1.93x |
| 6 | NEAR/USD | 77.810 | 2.6432 | +0.79% | 1.05x |
| 7 | LTC/USD | 74.708 | 41.36 | +0.15% | 2.52x |
| 8 | ATOM/USD | 69.979 | 1.014 | +0.72% | 0.77x |
| 9 | XBT/USD | 67.081 | 50810.2 | -0.03% | 1.59x |
| 10 | ADA/USD | 66.197 | 0.129223 | +0.27% | 2.23x |
| 11 | XDG/USD | 66.064 | 0.0478804 | +0.15% | 2.91x |
| 12 | XRP/USD | 56.651 | 0.75868 | +0.16% | 2.20x |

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

- Persisted scans: 6039; predictions: 58488; observations: 3647137.
- Matured sampled outcomes across 1/6/24/48h: 179644; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1237 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52941996004 · **Generation:** 6039 · **Legacy run:** 52941996004
**Main quote time:** 2026-12-31T09:50:23.038587+00:00 · **Legacy report time:** 2026-12-31T09:50:57.499826+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 1046.14 | 98.57 | +0.03% | 1.08x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | CC/USD | 0.10342 | 97.41 | +0.45% | 0.69x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.07885 | 96.94 | +1.52% | 0.32x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | DASH/USD | 35.799 | 90.52 | -0.11% | 1.93x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD ⭐ | 41.36 | 90.43 | +0.15% | 2.52x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 69.56 | 90.35 | +0.19% | 0.93x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | NEAR/USD ⭐ | 2.6432 | 82.24 | +0.79% | 1.05x | STRONG 86/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0478804 | 81.81 | +0.15% | 2.91x | STRONG 96/100 | HIGH 55/100 | Watch |
| 9 | ADA/USD | 0.129223 | 79.88 | +0.27% | 2.23x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 10 | XBT/USD | 50810.2 | 72.79 | -0.03% | 1.59x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | ATOM/USD | 1.014 | 71.29 | +0.72% | 0.77x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 12 | XRP/USD | 0.75868 | 69.47 | +0.16% | 2.20x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6365 | 88.13 | +0.79% | 1.05x | 30105 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 41.42 | 86.52 | +0.15% | 2.52x | 19475 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0479312 | 81.09 | +0.15% | 2.91x | 6974 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, NEAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

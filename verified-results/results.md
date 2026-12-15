# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T11:08:01.733105+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49525345525
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44d3c5e6e6fd5ec54785fc63c08d032effd5fd10 (atomic ledger/results publication)
**Ledger generation:** 4235 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03598 | 93.340 | 81.356 | +4.56% | +0.28% | 2.06x | 2.8 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09566 | 76.967 | 80.200 | +5.12% | +0.47% | 0.44x | 9.4 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04248 | 75.599 | 69.718 | +10.57% | -0.87% | 2.02x | 14.2 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | MON/USD | 0.00779 | 73.775 | 79.638 | +7.15% | -0.63% | 0.73x | 12.8 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | CC/USD | 0.07296 | 72.337 | 66.354 | +4.30% | -0.14% | 1.67x | 2.7 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 113.4 | 69.841 | 55.924 | +1.99% | +0.33% | 2.23x | 6.2 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 146.5935 | 67.790 | 61.835 | +1.57% | +0.19% | 1.50x | 8.2 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74876 | 57.505 | 58.107 | +0.45% | +0.44% | 0.72x | 0.1 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 6.9233 | 56.984 | 53.771 | +0.49% | +0.50% | 1.07x | 5.9 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ADA/USD | 0.120187 | 53.028 | 58.080 | +2.11% | +0.36% | 0.31x | 5.5 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | VVV/USD | 21.799 | 52.255 | 49.377 | +1.30% | -0.16% | 1.37x | 7.3 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 3.8053 | 43.662 | 43.422 | +0.33% | +0.18% | 0.93x | 4.2 | 2026-12-15T11:07:52.767330+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 81.356 | 0.03598 | +0.28% | 2.06x |
| 2 | ALGO/USD | 80.200 | 0.09566 | +0.47% | 0.44x |
| 3 | MON/USD | 79.638 | 0.00779 | -0.63% | 0.73x |
| 4 | SAPIEN/USD | 69.718 | 0.04248 | -0.87% | 2.02x |
| 5 | CC/USD | 66.354 | 0.07296 | -0.14% | 1.67x |
| 6 | TAO/USD | 61.835 | 146.5935 | +0.19% | 1.50x |
| 7 | XRP/USD | 58.107 | 0.74876 | +0.44% | 0.72x |
| 8 | ADA/USD | 58.080 | 0.120187 | +0.36% | 0.31x |
| 9 | QNT/USD | 55.924 | 113.4 | +0.33% | 2.23x |
| 10 | LINK/USD | 53.771 | 6.9233 | +0.50% | 1.07x |
| 11 | VVV/USD | 49.377 | 21.799 | -0.16% | 1.37x |
| 12 | UNI/USD | 43.422 | 3.8053 | +0.18% | 0.93x |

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

- Persisted scans: 4235; predictions: 40732; observations: 2561747.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36970. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49525345525 · **Generation:** 4235 · **Legacy run:** 49525345525
**Main quote time:** 2026-12-15T11:08:01.733105+00:00 · **Legacy report time:** 2026-12-15T11:08:28.884416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03598 | 93.34 | +0.28% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.09566 | 76.97 | +0.47% | 0.44x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 3 | SAPIEN/USD | 0.04248 | 75.60 | -0.87% | 2.02x | MODERATE 63/100 | VERY_HIGH 72/100 | Watch |
| 4 | MON/USD | 0.00779 | 73.77 | -0.63% | 0.73x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 5 | CC/USD | 0.07296 | 72.34 | -0.14% | 1.67x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD ⭐ | 113.4 | 69.84 | +0.33% | 2.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD | 146.5935 | 67.79 | +0.19% | 1.50x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.74876 | 57.50 | +0.44% | 0.72x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 6.9233 | 56.98 | +0.50% | 1.07x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | ADA/USD | 0.120187 | 53.03 | +0.36% | 0.31x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | VVV/USD | 21.799 | 52.26 | -0.16% | 1.37x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 3.8053 | 43.66 | +0.18% | 0.93x | WEAK 42/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.036 | 97.01 | +0.28% | 2.06x | 22084 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.7533 | 66.49 | +0.27% | 1.59x | 3902 | STRONG 73/100 | HIGH 66/100 | Watch |
| 3 | ENA/USD | 0.1021 | 65.13 | +0.59% | 1.50x | 3875 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD ⭐ | 113.46 | 64.08 | +0.33% | 2.23x | 6585 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

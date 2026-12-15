# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T10:48:27.471467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49521779057
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b00315167f32c5f20c7a482b362e99d781a68b52 (atomic ledger/results publication)
**Ledger generation:** 4233 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03595 | 78.091 | 81.272 | +4.48% | +0.36% | 0.50x | 2.8 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09529 | 72.169 | 77.858 | +4.71% | -0.44% | 0.65x | 8.4 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | CC/USD | 0.073 | 70.740 | 64.139 | +4.36% | +0.65% | 1.34x | 8.2 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MON/USD | 0.00789 | 68.605 | 73.434 | +8.53% | -0.88% | 0.96x | 25.4 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | ADA/USD | 0.119879 | 68.565 | 56.822 | +1.85% | +0.10% | 2.13x | 5.9 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 3.8085 | 62.466 | 44.060 | +0.41% | +0.68% | 5.64x | 4.5 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | INJ/USD | 4.792 | 60.621 | 63.566 | +3.66% | -0.39% | 0.90x | 8.4 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 6.91282 | 58.482 | 53.309 | +0.33% | +0.50% | 1.27x | 4.5 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 21.89 | 51.768 | 52.116 | +1.72% | +0.11% | 0.91x | 7.8 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TAO/USD | 146.0149 | 51.055 | 60.715 | +1.16% | -0.39% | 0.23x | 4.9 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | QNT/USD | 113.42 | 47.504 | 55.958 | +2.01% | +0.07% | 0.12x | 6.2 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LDO/USD | 0.1821 | 43.949 | 28.671 | +0.50% | +0.11% | 2.47x | 11.0 | 2026-12-15T10:48:17.887057+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 81.272 | 0.03595 | +0.36% | 0.50x |
| 2 | ALGO/USD | 77.858 | 0.09529 | -0.44% | 0.65x |
| 3 | MON/USD | 73.434 | 0.00789 | -0.88% | 0.96x |
| 4 | CC/USD | 64.139 | 0.073 | +0.65% | 1.34x |
| 5 | INJ/USD | 63.566 | 4.792 | -0.39% | 0.90x |
| 6 | TAO/USD | 60.715 | 146.0149 | -0.39% | 0.23x |
| 7 | ADA/USD | 56.822 | 0.119879 | +0.10% | 2.13x |
| 8 | QNT/USD | 55.958 | 113.42 | +0.07% | 0.12x |
| 9 | LINK/USD | 53.309 | 6.91282 | +0.50% | 1.27x |
| 10 | VVV/USD | 52.116 | 21.89 | +0.11% | 0.91x |
| 11 | UNI/USD | 44.060 | 3.8085 | +0.68% | 5.64x |
| 12 | LDO/USD | 28.671 | 0.1821 | +0.11% | 2.47x |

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

- Persisted scans: 4233; predictions: 40708; observations: 2560577.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36914. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49521779057 · **Generation:** 4233 · **Legacy run:** 49521779057
**Main quote time:** 2026-12-15T10:48:27.471467+00:00 · **Legacy report time:** 2026-12-15T10:49:00.164236+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03595 | 78.09 | +0.36% | 0.50x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.09529 | 72.17 | -0.44% | 0.65x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 3 | CC/USD ⭐ | 0.073 | 70.74 | +0.65% | 1.34x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | MON/USD | 0.00789 | 68.60 | -0.88% | 0.96x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | ADA/USD ⭐ | 0.119879 | 68.57 | +0.10% | 2.13x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 3.8085 | 62.47 | +0.68% | 5.64x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | INJ/USD | 4.792 | 60.62 | -0.39% | 0.90x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 6.91282 | 58.48 | +0.50% | 1.27x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 9 | VVV/USD | 21.89 | 51.77 | +0.11% | 0.91x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 10 | TAO/USD | 146.0149 | 51.06 | -0.39% | 0.23x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | QNT/USD | 113.42 | 47.50 | +0.07% | 0.12x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | LDO/USD | 0.1821 | 43.95 | +0.11% | 2.47x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07295 | 79.19 | +0.65% | 1.34x | 5771 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ADA/USD ⭐ | 0.119804 | 60.15 | +0.10% | 2.13x | 7370 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

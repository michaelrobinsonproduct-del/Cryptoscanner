# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T10:26:22.928750+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50274810396
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54f7b06dc843816dd365eb95eccd9e05fcbe1a94 (atomic ledger/results publication)
**Ledger generation:** 4580 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00841 | 84.011 | 84.892 | +5.52% | +0.84% | 0.49x | 11.9 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LINK/USD | 7.50896 | 73.452 | 58.073 | +0.80% | +0.08% | 5.50x | 2.9 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DRV/USD | 0.35211 | 70.659 | 73.072 | +10.83% | +0.66% | 0.43x | 11.6 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2357 | 67.495 | 55.957 | +0.26% | -0.05% | 2.18x | 1.8 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.48 | 66.117 | 65.074 | +1.55% | +0.14% | 1.03x | 1.6 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.07516 | 57.860 | 57.901 | +2.69% | +1.06% | 0.47x | 1.3 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.280718 | 56.220 | 46.981 | +0.90% | +0.11% | 1.87x | 0.7 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BLESS/USD | 0.009647 | 51.121 | 57.635 | +6.23% | +0.39% | 0.15x | 43.7 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | WEAK 41/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10292 | 50.238 | 56.038 | +0.84% | -1.36% | 1.10x | 9.7 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | VVV/USD | 26.415 | 45.730 | 51.222 | +1.26% | +0.49% | 0.20x | 7.6 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AUD/USD | 0.64634 | 38.093 | 40.851 | +0.27% | -0.03% | 0.74x | 0.5 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | WLD/USD | 0.2226 | 36.535 | 43.639 | +0.59% | -0.36% | 0.47x | 9.0 | 2026-12-18T10:26:14.550458+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.892 | 0.00841 | +0.84% | 0.49x |
| 2 | DRV/USD | 73.072 | 0.35211 | +0.66% | 0.43x |
| 3 | HYPE/USD | 65.074 | 63.48 | +0.14% | 1.03x |
| 4 | LINK/USD | 58.073 | 7.50896 | +0.08% | 5.50x |
| 5 | CC/USD | 57.901 | 0.07516 | +1.06% | 0.47x |
| 6 | BLESS/USD | 57.635 | 0.009647 | +0.39% | 0.15x |
| 7 | ALGO/USD | 56.038 | 0.10292 | -1.36% | 1.10x |
| 8 | NEAR/USD | 55.957 | 2.2357 | -0.05% | 2.18x |
| 9 | VVV/USD | 51.222 | 26.415 | +0.49% | 0.20x |
| 10 | TRX/USD | 46.981 | 0.280718 | +0.11% | 1.87x |
| 11 | WLD/USD | 43.639 | 0.2226 | -0.36% | 0.47x |
| 12 | AUD/USD | 40.851 | 0.64634 | -0.03% | 0.74x |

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

- Persisted scans: 4580; predictions: 44829; observations: 2767923.
- Matured sampled outcomes across 1/6/24/48h: 134119; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50274810396 · **Generation:** 4580 · **Legacy run:** 50274810396
**Main quote time:** 2026-12-18T10:26:22.928750+00:00 · **Legacy report time:** 2026-12-18T10:26:51.119708+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00841 | 84.01 | +0.84% | 0.49x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 2 | LINK/USD ⭐ | 7.50896 | 73.45 | +0.08% | 5.50x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | DRV/USD | 0.35211 | 70.66 | +0.66% | 0.43x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | NEAR/USD | 2.2357 | 67.49 | -0.05% | 2.18x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD ⭐ | 63.48 | 66.12 | +0.14% | 1.03x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.07516 | 57.86 | +1.06% | 0.47x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.280718 | 56.22 | +0.11% | 1.87x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 8 | BLESS/USD | 0.009647 | 51.12 | +0.39% | 0.15x | WEAK 41/100 | EXTREME 97/100 | Do nothing |
| 9 | ALGO/USD | 0.10292 | 50.24 | -1.36% | 1.10x | WEAK 35/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | VVV/USD | 26.415 | 45.73 | +0.49% | 0.20x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | AUD/USD | 0.64634 | 38.09 | -0.03% | 0.74x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | WLD/USD | 0.2226 | 36.53 | -0.36% | 0.47x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.0924 | 73.66 | +1.44% | 2.82x | 2859 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 63.42 | 66.87 | +0.14% | 1.03x | 15943 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD ⭐ | 7.50896 | 62.26 | +0.08% | 5.50x | 6043 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

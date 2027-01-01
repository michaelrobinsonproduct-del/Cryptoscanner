# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T14:18:23.743467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53149680912
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98a218c5420b3b9608e91f850690f3d2f722dc8c (atomic ledger/results publication)
**Ledger generation:** 6157 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.129943 | 95.503 | 81.681 | +4.29% | -0.24% | 2.83x | 6.7 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6969 | 94.390 | 97.775 | +7.99% | +0.22% | 0.55x | 4.4 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 37.489 | 91.916 | 89.843 | +7.92% | +0.41% | 1.00x | 8.0 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 72.5 | 85.580 | 78.139 | +3.60% | -0.12% | 1.81x | 4.1 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10529 | 81.654 | 79.026 | +8.42% | -1.39% | 1.96x | 16.2 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.0434 | 78.020 | 80.465 | +6.98% | -0.02% | 0.77x | 2.3 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003835 | 73.853 | 73.635 | +4.44% | -0.05% | 1.05x | 5.2 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5613 | 71.268 | 69.662 | +2.22% | -0.41% | 1.36x | 1.8 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1185 | 69.791 | 71.837 | +6.56% | +0.08% | 0.75x | 8.5 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1278 | 68.883 | 70.107 | +4.58% | -0.62% | 1.19x | 7.8 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.046525 | 66.544 | 52.756 | +0.99% | -0.24% | 2.79x | 0.5 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2615 | 64.409 | 73.776 | +7.84% | -0.61% | 0.37x | 7.7 | 2027-01-01T14:18:15.330484+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.775 | 2.6969 | +0.22% | 0.55x |
| 2 | VVV/USD | 89.843 | 37.489 | +0.41% | 1.00x |
| 3 | ADA/USD | 81.681 | 0.129943 | -0.24% | 2.83x |
| 4 | NIGHT/USD | 80.465 | 0.0434 | -0.02% | 0.77x |
| 5 | USELESS/USD | 79.026 | 0.10529 | -1.39% | 1.96x |
| 6 | HYPE/USD | 78.139 | 72.5 | -0.12% | 1.81x |
| 7 | TIA/USD | 73.776 | 0.2615 | -0.61% | 0.37x |
| 8 | PUMP/USD | 73.635 | 0.003835 | -0.05% | 1.05x |
| 9 | PONS/USD | 71.837 | 0.1185 | +0.08% | 0.75x |
| 10 | ENA/USD | 70.107 | 0.1278 | -0.62% | 1.19x |
| 11 | SUI/USD | 69.662 | 0.5613 | -0.41% | 1.36x |
| 12 | XDG/USD | 52.756 | 0.046525 | -0.24% | 2.79x |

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

- Persisted scans: 6157; predictions: 59775; observations: 3718583.
- Matured sampled outcomes across 1/6/24/48h: 185770; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53149680912 · **Generation:** 6157 · **Legacy run:** 53149680912
**Main quote time:** 2027-01-01T14:18:23.743467+00:00 · **Legacy report time:** 2027-01-01T14:19:01.780948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.129943 | 95.50 | -0.24% | 2.83x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.6969 | 94.39 | +0.22% | 0.55x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD ⭐ | 37.489 | 91.92 | +0.41% | 1.00x | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 72.5 | 85.58 | -0.12% | 1.81x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | USELESS/USD | 0.10529 | 81.65 | -1.39% | 1.96x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 6 | NIGHT/USD | 0.0434 | 78.02 | -0.02% | 0.77x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 7 | PUMP/USD | 0.003835 | 73.85 | -0.05% | 1.05x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | SUI/USD | 0.5613 | 71.27 | -0.41% | 1.36x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | PONS/USD | 0.1185 | 69.79 | +0.08% | 0.75x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 10 | ENA/USD | 0.1278 | 68.88 | -0.62% | 1.19x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.046525 | 66.54 | -0.24% | 2.79x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | TIA/USD | 0.2615 | 64.41 | -0.61% | 0.37x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.433 | 85.77 | +0.41% | 1.00x | 7935 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

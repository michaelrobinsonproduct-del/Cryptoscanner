# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T02:11:08.543297+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53073294158
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f2033f7e34568781a8b94ddfb6770fc314e834d (atomic ledger/results publication)
**Ledger generation:** 6107 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.13772 | 59.833 | 52.137 | +2.52% | +0.41% | 1.57x | 5.8 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.00624 | 58.505 | 50.646 | +4.33% | +1.27% | 1.15x | 20.9 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | TAO/USD | 152.9432 | 58.033 | 52.659 | +0.29% | +0.50% | 1.29x | 8.7 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 396.9 | 47.876 | 44.829 | +0.33% | +0.52% | 1.05x | 8.6 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.41 | 38.759 | 38.230 | +0.71% | -0.04% | 1.07x | 5.0 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | SEI/USD | 0.03 | 38.719 | 38.988 | +1.52% | +0.67% | 0.64x | 6.7 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SHIB/USD | 2.974e-06 | 28.265 | 35.133 | +0.54% | +0.07% | 0.28x | 6.7 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 8 | ATOM/USD | 0.9523 | 25.133 | 28.661 | +0.25% | +0.39% | 0.45x | 11.6 | 2027-01-01T02:10:59.775121+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 52.659 | 152.9432 | +0.50% | 1.29x |
| 2 | ONDO/USD | 52.137 | 0.13772 | +0.41% | 1.57x |
| 3 | DRIFT/USD | 50.646 | 0.00624 | +1.27% | 1.15x |
| 4 | XMR/USD | 44.829 | 396.9 | +0.52% | 1.05x |
| 5 | SEI/USD | 38.988 | 0.03 | +0.67% | 0.64x |
| 6 | PEARL/USD | 38.230 | 1.41 | -0.04% | 1.07x |
| 7 | SHIB/USD | 35.133 | 2.974e-06 | +0.07% | 0.28x |
| 8 | ATOM/USD | 28.661 | 0.9523 | +0.39% | 0.45x |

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

- Persisted scans: 6107; predictions: 59190; observations: 3688285.
- Matured sampled outcomes across 1/6/24/48h: 183286; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1350 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53073294158 · **Generation:** 6107 · **Legacy run:** 53073294158
**Main quote time:** 2027-01-01T02:11:08.543297+00:00 · **Legacy report time:** 2027-01-01T02:11:45.111819+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.13772 | 59.83 | +0.41% | 1.57x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 2 | DRIFT/USD ⭐ | 0.00624 | 58.51 | +1.27% | 1.15x | MODERATE 64/100 | EXTREME 86/100 | Do nothing |
| 3 | TAO/USD ⭐ | 152.9432 | 58.03 | +0.50% | 1.29x | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 396.9 | 47.88 | +0.52% | 1.05x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | PEARL/USD | 1.41 | 38.76 | -0.04% | 1.07x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | SEI/USD | 0.03 | 38.72 | +0.67% | 0.64x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 7 | SHIB/USD | 2.974e-06 | 28.26 | +0.07% | 0.28x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 8 | ATOM/USD | 0.9523 | 25.13 | +0.39% | 0.45x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006242 | 74.88 | +1.27% | 1.15x | 3232 | STRONG 77/100 | VERY_HIGH 80/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.13772 | 60.14 | +0.41% | 1.57x | 8563 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 152.9432 | 53.14 | +0.50% | 1.29x | 22011 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | HBAR/USD | 0.04311 | 44.74 | +0.12% | 3.64x | 6548 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 396.9 | 39.14 | +0.52% | 1.05x | 6156 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ONDO/USD, DRIFT/USD, TAO/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T05:47:09.557658+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53095707675
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9b6228828d15caff856eaa9443cfb80f758210ae (atomic ledger/results publication)
**Ledger generation:** 6122 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04265 | 93.335 | 79.439 | +5.13% | +3.21% | 0.78x | 11.8 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006486 | 90.329 | 66.152 | +8.44% | +1.84% | 6.75x | 20.1 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5319 | 64.828 | 63.119 | +1.39% | +0.07% | 1.14x | 3.2 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 35.267 | 63.910 | 61.425 | +1.52% | +0.24% | 1.13x | 7.7 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | MON/USD | 0.00902 | 58.371 | 61.545 | +4.16% | +0.11% | 0.63x | 11.1 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.13725 | 47.941 | 50.141 | +2.17% | +0.15% | 0.70x | 5.8 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XMR/USD | 397.72 | 41.186 | 47.433 | +0.53% | -0.06% | 0.40x | 5.5 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4077 | 34.472 | 37.146 | +0.55% | -0.06% | 0.76x | 5.7 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5245 | 33.039 | 39.642 | +0.58% | +0.29% | 0.20x | 3.8 | 2027-01-01T05:47:02.605355+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.439 | 0.04265 | +3.21% | 0.78x |
| 2 | DRIFT/USD | 66.152 | 0.006486 | +1.84% | 6.75x |
| 3 | NEAR/USD | 63.119 | 2.5319 | +0.07% | 1.14x |
| 4 | MON/USD | 61.545 | 0.00902 | +0.11% | 0.63x |
| 5 | VVV/USD | 61.425 | 35.267 | +0.24% | 1.13x |
| 6 | ONDO/USD | 50.141 | 0.13725 | +0.15% | 0.70x |
| 7 | XMR/USD | 47.433 | 397.72 | -0.06% | 0.40x |
| 8 | DOT/USD | 39.642 | 0.5245 | +0.29% | 0.20x |
| 9 | PEARL/USD | 37.146 | 1.4077 | -0.06% | 0.76x |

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

- Persisted scans: 6122; predictions: 59356; observations: 3697375.
- Matured sampled outcomes across 1/6/24/48h: 184033; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1381 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53095707675 · **Generation:** 6122 · **Legacy run:** 53095707675
**Main quote time:** 2027-01-01T05:47:09.557658+00:00 · **Legacy report time:** 2027-01-01T05:48:04.255388+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04265 | 93.34 | +3.21% | 0.78x | STRONG 72/100 | VERY_HIGH 78/100 | Watch |
| 2 | DRIFT/USD ⭐ | 0.006486 | 90.33 | +1.84% | 6.75x | STRONG 100/100 | VERY_HIGH 79/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5319 | 64.83 | +0.07% | 1.14x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD ⭐ | 35.267 | 63.91 | +0.24% | 1.13x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | MON/USD | 0.00902 | 58.37 | +0.11% | 0.63x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | ONDO/USD | 0.13725 | 47.94 | +0.15% | 0.70x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 7 | XMR/USD | 397.72 | 41.19 | -0.06% | 0.40x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEARL/USD | 1.4077 | 34.47 | -0.06% | 0.76x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | DOT/USD | 0.5245 | 33.04 | +0.29% | 0.20x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006518 | 84.22 | +1.84% | 6.75x | 4807 | STRONG 97/100 | VERY_HIGH 79/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5343 | 63.43 | +0.07% | 1.14x | 19705 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD ⭐ | 35.276 | 63.07 | +0.24% | 1.13x | 9703 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DRIFT/USD, NEAR/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T22:36:51.677072+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52018301824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f7b7d29d1127939a79552f0d716d69f4136b6d17 (atomic ledger/results publication)
**Ledger generation:** 5514 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 182.9816 | 106.666 | 87.643 | +5.33% | +0.80% | 3.26x | 9.3 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.108038 | 62.809 | 57.071 | +3.11% | -0.15% | 1.65x | 0.1 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 3 | VVV/USD | 32.948 | 53.828 | 47.342 | +1.55% | -0.55% | 1.92x | 4.2 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.491 | 52.086 | 37.920 | +0.45% | -0.17% | 4.96x | 6.0 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03801 | 39.064 | 38.550 | +0.56% | +0.11% | 1.00x | 2.6 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 6 | CC/USD | 0.09021 | 37.352 | 44.735 | +1.69% | -0.23% | 0.38x | 7.8 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | FUN/USD | 0.00886 | 28.960 | 35.473 | +3.02% | -0.11% | 0.41x | 33.9 | 2026-12-26T22:36:46.705365+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 87.643 | 182.9816 | +0.80% | 3.26x |
| 2 | CAP/USD | 57.071 | 0.108038 | -0.15% | 1.65x |
| 3 | VVV/USD | 47.342 | 32.948 | -0.55% | 1.92x |
| 4 | CC/USD | 44.735 | 0.09021 | -0.23% | 0.38x |
| 5 | NIGHT/USD | 38.550 | 0.03801 | +0.11% | 1.00x |
| 6 | UNI/USD | 37.920 | 4.491 | -0.17% | 4.96x |
| 7 | FUN/USD | 35.473 | 0.00886 | -0.11% | 0.41x |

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

- Persisted scans: 5514; predictions: 53299; observations: 3329755.
- Matured sampled outcomes across 1/6/24/48h: 161149; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 52018301824 · **Generation:** 5514 · **Legacy run:** 52018301824
**Main quote time:** 2026-12-26T22:36:51.677072+00:00 · **Legacy report time:** 2026-12-26T22:37:24.408853+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 182.9816 | 106.67 | +0.80% | 3.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD | 0.108038 | 62.81 | -0.15% | 1.65x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 3 | VVV/USD | 32.948 | 53.83 | -0.55% | 1.92x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD | 4.491 | 52.09 | -0.17% | 4.96x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03801 | 39.06 | +0.11% | 1.00x | WEAK 40/100 | HIGH 67/100 | Watch |
| 6 | CC/USD | 0.09021 | 37.35 | -0.23% | 0.38x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | FUN/USD | 0.00886 | 28.96 | -0.11% | 0.41x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 182.7799 | 96.88 | +0.80% | 3.26x | 16701 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

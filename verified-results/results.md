# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T00:41:36.188644+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51694891790
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcae2a05bd9c91853786ffffba5bc4fce5511e51 (atomic ledger/results publication)
**Ledger generation:** 5327 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03653 | 58.966 | 50.055 | +0.61% | +0.14% | 1.82x | 5.5 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZBCN/USD | 0.001447 | 52.080 | 39.142 | +2.62% | -0.41% | 8.79x | 20.7 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | QNT/USD | 119.48 | 45.917 | 40.867 | +0.28% | -0.15% | 1.58x | 9.2 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LIGHTER/USD | 2.628 | 45.284 | 42.707 | +1.74% | +0.11% | 1.20x | 11.4 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CC/USD | 0.0831 | 44.404 | 40.116 | +0.73% | +0.56% | 1.15x | 1.2 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.66503 | 31.450 | 33.559 | +1.03% | -0.46% | 1.02x | 31.6 | 2026-12-25T00:41:29.831504+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 50.055 | 0.03653 | +0.14% | 1.82x |
| 2 | LIGHTER/USD | 42.707 | 2.628 | +0.11% | 1.20x |
| 3 | QNT/USD | 40.867 | 119.48 | -0.15% | 1.58x |
| 4 | CC/USD | 40.116 | 0.0831 | +0.56% | 1.15x |
| 5 | ZBCN/USD | 39.142 | 0.001447 | -0.41% | 8.79x |
| 6 | DGAI/USD | 33.559 | 0.66503 | -0.46% | 1.02x |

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

- Persisted scans: 5327; predictions: 51642; observations: 3216991.
- Matured sampled outcomes across 1/6/24/48h: 153452; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51694891790 · **Generation:** 5327 · **Legacy run:** 51694891790
**Main quote time:** 2026-12-25T00:41:36.188644+00:00 · **Legacy report time:** 2026-12-25T00:42:01.616613+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03653 | 58.97 | +0.14% | 1.82x | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | ZBCN/USD | 0.001447 | 52.08 | -0.41% | 8.79x | MODERATE 46/100 | EXTREME 85/100 | Do nothing |
| 3 | QNT/USD | 119.48 | 45.92 | -0.15% | 1.58x | WEAK 43/100 | HIGH 61/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.628 | 45.28 | +0.11% | 1.20x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 5 | CC/USD ⭐ | 0.0831 | 44.40 | +0.56% | 1.15x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | DGAI/USD | 0.66503 | 31.45 | -0.46% | 1.02x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0831 | 48.97 | +0.56% | 1.15x | 6580 | MODERATE 69/100 | HIGH 67/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03652 | 47.83 | +0.14% | 1.82x | 18972 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | LIGHTER/USD ⭐ | 2.628 | 47.79 | +0.11% | 1.20x | 3771 | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NIGHT/USD, LIGHTER/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

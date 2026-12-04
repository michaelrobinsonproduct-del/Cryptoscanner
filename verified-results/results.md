# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T04:14:29.508666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47264473742
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2f051a69a52d22b3e622af7b4be6c77b16c0d9c1 (atomic ledger/results publication)
**Ledger generation:** 2949 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09528 | 53.795 | 62.657 | +1.39% | -0.79% | 0.51x | 4.2 | 2026-12-04T04:14:26.122542+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | PEARL/USD | 1.5637 | 41.939 | 45.072 | +0.49% | -0.56% | 0.97x | 13.4 | 2026-12-04T04:14:26.122542+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 3 | CT/USD | 0.1449 | 31.301 | 36.919 | +2.19% | -0.41% | 0.64x | 20.7 | 2026-12-04T04:14:26.122542+00:00 | Not calibrated | WEAK 11/100 | EXTREME 93/100 | Do nothing | WATCH |
| 4 | WIF/USD | 0.1354 | 17.981 | 23.266 | +0.30% | -0.15% | 0.55x | 22.2 | 2026-12-04T04:14:26.122542+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | TRIA/USD | 0.002519 | 6.577 | 17.571 | +0.40% | -0.79% | 0.29x | 31.8 | 2026-12-04T04:14:26.122542+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 62.657 | 0.09528 | -0.79% | 0.51x |
| 2 | PEARL/USD | 45.072 | 1.5637 | -0.56% | 0.97x |
| 3 | CT/USD | 36.919 | 0.1449 | -0.41% | 0.64x |
| 4 | WIF/USD | 23.266 | 0.1354 | -0.15% | 0.55x |
| 5 | TRIA/USD | 17.571 | 0.002519 | -0.79% | 0.29x |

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

- Persisted scans: 2949; predictions: 27009; observations: 1788902.
- Matured sampled outcomes across 1/6/24/48h: 74309; gap abstentions: 29215. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47264473742 · **Generation:** 2949 · **Legacy run:** 47264473742
**Main quote time:** 2026-12-04T04:14:29.508666+00:00 · **Legacy report time:** 2026-12-04T04:15:12.958835+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09528 | 53.79 | -0.79% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | PEARL/USD | 1.5637 | 41.94 | -0.56% | 0.97x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |
| 3 | CT/USD | 0.1449 | 31.30 | -0.41% | 0.64x | WEAK 11/100 | EXTREME 93/100 | Do nothing |
| 4 | WIF/USD | 0.1354 | 17.98 | -0.15% | 0.55x | WEAK 4/100 | EXTREME 93/100 | Do nothing |
| 5 | TRIA/USD | 0.002519 | 6.58 | -0.79% | 0.29x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

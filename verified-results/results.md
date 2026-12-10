# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:04:04.995543+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48530738467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a5a5fe73d3779c85f22d2acb48f093e5abb96c3c (atomic ledger/results publication)
**Ledger generation:** 3667 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 600; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AAVE/USD | 93.25 | 71.942 | 53.489 | +0.64% | +0.69% | 6.27x | 5.4 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 796.92 | 66.768 | 53.871 | +0.28% | +1.56% | 1.51x | 6.2 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 25.547 | 64.668 | 69.764 | +2.78% | +0.79% | 0.10x | 5.9 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02435 | 53.095 | 41.161 | +1.76% | -0.61% | 6.91x | 8.2 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.48 | 45.822 | 46.462 | +2.88% | +0.83% | 0.52x | 12.9 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | FET/USD | 0.0874 | 42.148 | 35.916 | +0.58% | +0.34% | 1.45x | 22.9 | 2026-12-10T11:04:01.176174+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 69.764 | 25.547 | +0.79% | 0.10x |
| 2 | ZEC/USD | 53.871 | 796.92 | +1.56% | 1.51x |
| 3 | AAVE/USD | 53.489 | 93.25 | +0.69% | 6.27x |
| 4 | PEARL/USD | 46.462 | 1.48 | +0.83% | 0.52x |
| 5 | XDC/USD | 41.161 | 0.02435 | -0.61% | 6.91x |
| 6 | FET/USD | 35.916 | 0.0874 | +0.34% | 1.45x |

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

- Persisted scans: 3667; predictions: 34433; observations: 2221450.
- Matured sampled outcomes across 1/6/24/48h: 97115; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48530738467 · **Generation:** 3667 · **Legacy run:** 48530738467
**Main quote time:** 2026-12-10T11:04:04.995543+00:00 · **Legacy report time:** 2026-12-10T11:04:43.121989+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 93.25 | 71.94 | +0.69% | 6.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 796.92 | 66.77 | +1.56% | 1.51x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 25.547 | 64.67 | +0.79% | 0.10x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDC/USD | 0.02435 | 53.09 | -0.61% | 6.91x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 5 | PEARL/USD | 1.48 | 45.82 | +0.83% | 0.52x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 6 | FET/USD ⭐ | 0.0874 | 42.15 | +0.34% | 1.45x | MODERATE 66/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 93.19 | 56.22 | +0.69% | 6.27x | 7390 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 797.52 | 55.69 | +1.56% | 1.51x | 30687 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD | 0.5391 | 50.66 | +0.26% | 3.41x | 10429 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | FET/USD ⭐ | 0.0874 | 39.74 | +0.34% | 1.45x | 6641 | STRONG 70/100 | HIGH 61/100 | Watch |

**Same-run overlap:** AAVE/USD, ZEC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

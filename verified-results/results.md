# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T01:55:44.007109+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49194247724
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 19d8ecd084a73845d575bd7238fd37cda6257c24 (atomic ledger/results publication)
**Ledger generation:** 4060 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5233 | 74.418 | 56.634 | +0.69% | +0.56% | 2.70x | 6.3 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 3.9716 | 52.887 | 43.622 | +0.40% | -0.24% | 2.05x | 6.3 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DOT/USD | 0.56 | 50.897 | 35.808 | +0.67% | +0.02% | 8.17x | 1.8 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02692 | 39.434 | 43.815 | +2.40% | +0.60% | 0.26x | 11.1 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ADA/USD | 0.12485 | 38.160 | 41.700 | +0.94% | +0.17% | 0.56x | 5.7 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04751 | 34.145 | 34.788 | +0.64% | -0.08% | 0.98x | 4.2 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | PEPE/USD | 3.632e-06 | 27.744 | 37.370 | +0.36% | -0.41% | 0.24x | 2.8 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.85069 | 26.881 | 29.225 | +0.26% | -0.10% | 0.82x | 33.2 | 2026-12-14T01:55:37.610257+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 56.634 | 2.5233 | +0.56% | 2.70x |
| 2 | XPL/USD | 43.815 | 0.02692 | +0.60% | 0.26x |
| 3 | UNI/USD | 43.622 | 3.9716 | -0.24% | 2.05x |
| 4 | ADA/USD | 41.700 | 0.12485 | +0.17% | 0.56x |
| 5 | PEPE/USD | 37.370 | 3.632e-06 | -0.41% | 0.24x |
| 6 | DOT/USD | 35.808 | 0.56 | +0.02% | 8.17x |
| 7 | HBAR/USD | 34.788 | 0.04751 | -0.08% | 0.98x |
| 8 | DGAI/USD | 29.225 | 0.85069 | -0.10% | 0.82x |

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

- Persisted scans: 4060; predictions: 38924; observations: 2456476.
- Matured sampled outcomes across 1/6/24/48h: 115020; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49194247724 · **Generation:** 4060 · **Legacy run:** 49194247724
**Main quote time:** 2026-12-14T01:55:44.007109+00:00 · **Legacy report time:** 2026-12-14T01:56:24.406922+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5233 | 74.42 | +0.56% | 2.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 3.9716 | 52.89 | -0.24% | 2.05x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | DOT/USD | 0.56 | 50.90 | +0.02% | 8.17x | STRONG 70/100 | HIGH 60/100 | Watch |
| 4 | XPL/USD | 0.02692 | 39.43 | +0.60% | 0.26x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 5 | ADA/USD | 0.12485 | 38.16 | +0.17% | 0.56x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 6 | HBAR/USD | 0.04751 | 34.15 | -0.08% | 0.98x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | PEPE/USD | 3.632e-06 | 27.74 | -0.41% | 0.24x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | DGAI/USD | 0.85069 | 26.88 | -0.10% | 0.82x | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5221 | 53.12 | +0.56% | 2.70x | 8690 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

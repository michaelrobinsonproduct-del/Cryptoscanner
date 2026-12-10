# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T01:20:30.991178+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48446717772
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 492a1f0f98d40861f4af1114d7915707c32c592d (atomic ledger/results publication)
**Ledger generation:** 3614 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.07801 | 58.526 | 42.177 | +1.44% | +0.27% | 3.02x | 23.1 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04329 | 55.995 | 42.104 | +0.49% | +1.41% | 1.68x | 20.9 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 3 | BLESS/USD | 0.016471 | 32.242 | 28.548 | +0.26% | +0.43% | 1.16x | 18.9 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.02831 | 30.533 | 35.572 | +2.28% | -0.70% | 0.85x | 32.0 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | WEAK 10/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | XDC/USD | 0.02399 | 27.532 | 27.833 | +0.25% | -0.12% | 1.03x | 12.5 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4434 | 27.015 | 29.122 | +0.33% | +0.34% | 0.62x | 10.4 | 2026-12-10T01:20:28.867693+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 42.177 | 0.07801 | +0.27% | 3.02x |
| 2 | STRK/USD | 42.104 | 0.04329 | +1.41% | 1.68x |
| 3 | FIGHT/USD | 35.572 | 0.02831 | -0.70% | 0.85x |
| 4 | PEARL/USD | 29.122 | 1.4434 | +0.34% | 0.62x |
| 5 | BLESS/USD | 28.548 | 0.016471 | +0.43% | 1.16x |
| 6 | XDC/USD | 27.833 | 0.02399 | -0.12% | 1.03x |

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

- Persisted scans: 3614; predictions: 34027; observations: 2189738.
- Matured sampled outcomes across 1/6/24/48h: 95722; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48446717772 · **Generation:** 3614 · **Legacy run:** 48446717772
**Main quote time:** 2026-12-10T01:20:30.991178+00:00 · **Legacy report time:** 2026-12-10T01:21:09.865214+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07801 | 58.53 | +0.27% | 3.02x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04329 | 55.99 | +1.41% | 1.68x | STRONG 73/100 | HIGH 67/100 | Watch |
| 3 | BLESS/USD ⭐ | 0.016471 | 32.24 | +0.43% | 1.16x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 4 | FIGHT/USD | 0.02831 | 30.53 | -0.70% | 0.85x | WEAK 10/100 | EXTREME 85/100 | Do nothing |
| 5 | XDC/USD | 0.02399 | 27.53 | -0.12% | 1.03x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | PEARL/USD | 1.4434 | 27.02 | +0.34% | 0.62x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07801 | 56.30 | +0.27% | 3.02x | 13960 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04324 | 44.87 | +1.41% | 1.68x | 11195 | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | BLESS/USD ⭐ | 0.016471 | 30.73 | +0.43% | 1.16x | 2701 | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRUST/USD, STRK/USD, BLESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T20:28:54.730928+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49384384503
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 766e58ba89d6b45a972e040af00d6f59f6d42c04 (atomic ledger/results publication)
**Ledger generation:** 4155 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0404 | 62.747 | 71.539 | +5.18% | -0.19% | 0.22x | 12.4 | 2026-12-14T20:28:48.017953+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 2 | FIGHT/USD | 0.03867 | 60.650 | 38.881 | +2.25% | +1.74% | 2.31x | 20.7 | 2026-12-14T20:28:48.017953+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | CRO/USD | 0.03635 | 56.741 | 69.848 | +10.25% | -1.17% | 0.27x | 16.5 | 2026-12-14T20:28:48.017953+00:00 | Not calibrated | WEAK 28/100 | EXTREME 91/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.277964 | 41.141 | 41.353 | +0.64% | -0.08% | 1.02x | 1.4 | 2026-12-14T20:28:48.017953+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.0704 | 26.690 | 35.082 | +0.39% | -0.40% | 0.36x | 5.7 | 2026-12-14T20:28:48.017953+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 71.539 | 0.0404 | -0.19% | 0.22x |
| 2 | CRO/USD | 69.848 | 0.03635 | -1.17% | 0.27x |
| 3 | TRX/USD | 41.353 | 0.277964 | -0.08% | 1.02x |
| 4 | FIGHT/USD | 38.881 | 0.03867 | +1.74% | 2.31x |
| 5 | CC/USD | 35.082 | 0.0704 | -0.40% | 0.36x |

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

- Persisted scans: 4155; predictions: 40001; observations: 2513656.
- Matured sampled outcomes across 1/6/24/48h: 118945; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49384384503 · **Generation:** 4155 · **Legacy run:** 49384384503
**Main quote time:** 2026-12-14T20:28:54.730928+00:00 · **Legacy report time:** 2026-12-14T20:29:17.436848+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0404 | 62.75 | -0.19% | 0.22x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 2 | FIGHT/USD ⭐ | 0.03867 | 60.65 | +1.74% | 2.31x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | CRO/USD | 0.03635 | 56.74 | -1.17% | 0.27x | WEAK 28/100 | EXTREME 91/100 | Do nothing |
| 4 | TRX/USD | 0.277964 | 41.14 | -0.08% | 1.02x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 5 | CC/USD | 0.0704 | 26.69 | -0.40% | 0.36x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.03867 | 59.41 | +1.74% | 2.31x | 2389 | STRONG 80/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T09:53:21.654516+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46854897755
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** d7fa678a4e3f578d907eaeecda1fcf30e711e0ba (atomic ledger/results publication)
**Ledger generation:** 2712 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.0655 | 83.231 | 66.657 | +8.00% | +1.41% | 1.95x | 38.3 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | MON/USD | 0.00958 | 77.610 | 81.177 | +11.14% | -2.86% | 2.07x | 10.4 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | XDG/USD | 0.0589358 | 66.787 | 54.961 | +0.44% | -0.63% | 2.59x | 0.5 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRX/USD | 0.293157 | 66.339 | 50.661 | +1.69% | +0.14% | 2.56x | 0.6 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 148.85 | 63.569 | 62.256 | +3.80% | -0.41% | 1.34x | 6.0 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025967 | 55.019 | 36.800 | +1.26% | +0.64% | 3.98x | 5.8 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CT/USD | 0.1413 | 53.202 | 59.519 | +5.06% | -2.40% | 1.57x | 14.2 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3616.9 | 33.388 | 38.058 | +0.77% | -0.05% | 0.56x | 0.3 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | ATOM/USD | 1.187 | 30.833 | 39.254 | +1.12% | -0.17% | 0.24x | 5.1 | 2026-12-02T09:53:15.234865+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 81.177 | 0.00958 | -2.86% | 2.07x |
| 2 | PIEVERSE/USD | 66.657 | 3.0655 | +1.41% | 1.95x |
| 3 | QNT/USD | 62.256 | 148.85 | -0.41% | 1.34x |
| 4 | CT/USD | 59.519 | 0.1413 | -2.40% | 1.57x |
| 5 | XDG/USD | 54.961 | 0.0589358 | -0.63% | 2.59x |
| 6 | TRX/USD | 50.661 | 0.293157 | +0.14% | 2.56x |
| 7 | ATOM/USD | 39.254 | 1.187 | -0.17% | 0.24x |
| 8 | XAUT/USD | 38.058 | 3616.9 | -0.05% | 0.56x |
| 9 | SENT/USD | 36.800 | 0.025967 | +0.64% | 3.98x |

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

- Persisted scans: 2712; predictions: 24636; observations: 1644368.
- Matured sampled outcomes across 1/6/24/48h: 67171; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 296 (sampled only; not a success-rate estimate).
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

**Writer:** 46854897755 · **Generation:** 2712 · **Legacy run:** 46854897755
**Main quote time:** 2026-12-02T09:53:21.654516+00:00 · **Legacy report time:** 2026-12-02T09:54:34.533149+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.0655 | 83.23 | +1.41% | 1.95x | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | MON/USD | 0.00958 | 77.61 | -2.86% | 2.07x | MODERATE 64/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | XDG/USD | 0.0589358 | 66.79 | -0.63% | 2.59x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | TRX/USD ⭐ | 0.293157 | 66.34 | +0.14% | 2.56x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD | 148.85 | 63.57 | -0.41% | 1.34x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD ⭐ | 0.025967 | 55.02 | +0.64% | 3.98x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 7 | CT/USD | 0.1413 | 53.20 | -2.40% | 1.57x | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing |
| 8 | XAUT/USD | 3616.9 | 33.39 | -0.05% | 0.56x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | ATOM/USD | 1.187 | 30.83 | -0.17% | 0.24x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.293156 | 67.05 | +0.14% | 2.56x | 4950 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025998 | 49.37 | +0.64% | 3.98x | 4469 | STRONG 90/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TRX/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

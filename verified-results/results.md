# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T09:42:58.939099+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46853210302
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1f11a0427c83ae734fd6d2133c64f6baae42c03a (atomic ledger/results publication)
**Ledger generation:** 2711 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1668.39 | 71.283 | 57.809 | +0.41% | -0.31% | 5.54x | 0.1 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 150.01 | 65.987 | 70.381 | +4.61% | -0.25% | 0.68x | 1.3 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1199 | 61.445 | 52.103 | +3.63% | +0.75% | 1.56x | 8.3 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TRX/USD | 0.292609 | 57.555 | 49.063 | +1.50% | -0.02% | 1.86x | 1.3 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0590912 | 47.645 | 56.966 | +0.70% | -0.35% | 0.24x | 0.2 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | JUP/USD | 0.23936 | 45.213 | 37.066 | +0.40% | -0.17% | 1.90x | 10.0 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CT/USD | 0.1418 | 43.610 | 58.639 | +5.43% | -3.39% | 1.19x | 21.2 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 22/100 | EXTREME 96/100 | Do nothing | WATCH |
| 8 | PIEVERSE/USD | 3.0557 | 40.742 | 68.719 | +7.66% | -6.62% | 0.70x | 34.1 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3616.3 | 30.842 | 37.802 | +0.75% | -0.01% | 0.31x | 0.6 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | W/USD | 0.008953 | 30.485 | 33.477 | +0.27% | -0.19% | 0.80x | 1.1 | 2026-12-02T09:42:51.420082+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 70.381 | 150.01 | -0.25% | 0.68x |
| 2 | PIEVERSE/USD | 68.719 | 3.0557 | -6.62% | 0.70x |
| 3 | CT/USD | 58.639 | 0.1418 | -3.39% | 1.19x |
| 4 | ETH/USD | 57.809 | 1668.39 | -0.31% | 5.54x |
| 5 | XDG/USD | 56.966 | 0.0590912 | -0.35% | 0.24x |
| 6 | PONS/USD | 52.103 | 0.1199 | +0.75% | 1.56x |
| 7 | TRX/USD | 49.063 | 0.292609 | -0.02% | 1.86x |
| 8 | XAUT/USD | 37.802 | 3616.3 | -0.01% | 0.31x |
| 9 | JUP/USD | 37.066 | 0.23936 | -0.17% | 1.90x |
| 10 | W/USD | 33.477 | 0.008953 | -0.19% | 0.80x |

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

- Persisted scans: 2711; predictions: 24627; observations: 1643757.
- Matured sampled outcomes across 1/6/24/48h: 67128; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 296 (sampled only; not a success-rate estimate).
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

**Writer:** 46853210302 · **Generation:** 2711 · **Legacy run:** 46853210302
**Main quote time:** 2026-12-02T09:42:58.939099+00:00 · **Legacy report time:** 2026-12-02T09:43:59.243514+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1668.39 | 71.28 | -0.31% | 5.54x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 150.01 | 65.99 | -0.25% | 0.68x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 3 | PONS/USD | 0.1199 | 61.44 | +0.75% | 1.56x | STRONG 76/100 | HIGH 67/100 | Watch |
| 4 | TRX/USD | 0.292609 | 57.56 | -0.02% | 1.86x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0590912 | 47.65 | -0.35% | 0.24x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | JUP/USD | 0.23936 | 45.21 | -0.17% | 1.90x | WEAK 38/100 | HIGH 67/100 | Watch |
| 7 | CT/USD | 0.1418 | 43.61 | -3.39% | 1.19x | WEAK 22/100 | EXTREME 96/100 | Do nothing |
| 8 | PIEVERSE/USD | 3.0557 | 40.74 | -6.62% | 0.70x | WEAK 15/100 | EXTREME 92/100 | Do nothing |
| 9 | XAUT/USD | 3616.3 | 30.84 | -0.01% | 0.31x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | W/USD | 0.008953 | 30.48 | -0.19% | 0.80x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00964 | 84.27 | +1.67% | 1.61x | 9887 | STRONG 82/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

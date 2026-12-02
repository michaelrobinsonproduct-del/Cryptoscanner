# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:13:18.836137+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46922955476
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 379c8affee481c8cd4d4c164c3c208c5d16dcedd (atomic ledger/results publication)
**Ledger generation:** 2749 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BILL/USD | 0.004658 | 78.503 | 66.306 | +9.24% | +1.67% | 1.39x | 19.4 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SENT/USD | 0.027379 | 78.147 | 76.309 | +6.76% | +0.87% | 0.75x | 0.4 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ETH/USD | 1668.75 | 60.435 | 57.961 | +0.43% | +0.39% | 1.05x | 0.1 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | QNT/USD | 148.69 | 60.059 | 62.002 | +3.69% | +0.51% | 0.55x | 6.1 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.67 | 56.786 | 51.059 | +0.40% | +0.13% | 1.51x | 3.0 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 183.1387 | 54.182 | 51.927 | +0.83% | +0.58% | 0.93x | 7.4 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CC/USD | 0.07742 | 51.957 | 54.725 | +3.21% | +0.17% | 0.64x | 6.5 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | TRX/USD | 0.291608 | 50.081 | 47.383 | +1.16% | -0.22% | 1.38x | 0.0 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 8.96236 | 49.296 | 54.616 | +0.64% | +0.33% | 0.30x | 2.6 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CRV/USD | 0.17365 | 46.397 | 30.267 | +0.42% | +0.23% | 4.53x | 9.8 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0588729 | 45.618 | 51.760 | +0.33% | +0.40% | 0.19x | 0.0 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | INJ/USD | 6.089 | 41.500 | 35.966 | +0.26% | +0.31% | 1.40x | 4.9 | 2026-12-02T16:13:09.751051+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 76.309 | 0.027379 | +0.87% | 0.75x |
| 2 | BILL/USD | 66.306 | 0.004658 | +1.67% | 1.39x |
| 3 | QNT/USD | 62.002 | 148.69 | +0.51% | 0.55x |
| 4 | ETH/USD | 57.961 | 1668.75 | +0.39% | 1.05x |
| 5 | CC/USD | 54.725 | 0.07742 | +0.17% | 0.64x |
| 6 | LINK/USD | 54.616 | 8.96236 | +0.33% | 0.30x |
| 7 | TAO/USD | 51.927 | 183.1387 | +0.58% | 0.93x |
| 8 | XDG/USD | 51.760 | 0.0588729 | +0.40% | 0.19x |
| 9 | SUI/USD | 51.059 | 0.67 | +0.13% | 1.51x |
| 10 | TRX/USD | 47.383 | 0.291608 | -0.22% | 1.38x |
| 11 | INJ/USD | 35.966 | 6.089 | +0.31% | 1.40x |
| 12 | CRV/USD | 30.267 | 0.17365 | +0.23% | 4.53x |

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

- Persisted scans: 2749; predictions: 25054; observations: 1666975.
- Matured sampled outcomes across 1/6/24/48h: 68866; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46922955476 · **Generation:** 2749 · **Legacy run:** 46922955476
**Main quote time:** 2026-12-02T16:13:18.836137+00:00 · **Legacy report time:** 2026-12-02T16:14:18.229396+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004658 | 78.50 | +1.67% | 1.39x | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 2 | SENT/USD | 0.027379 | 78.15 | +0.87% | 0.75x | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD ⭐ | 1668.75 | 60.44 | +0.39% | 1.05x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | QNT/USD | 148.69 | 60.06 | +0.51% | 0.55x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.67 | 56.79 | +0.13% | 1.51x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD | 183.1387 | 54.18 | +0.58% | 0.93x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | CC/USD | 0.07742 | 51.96 | +0.17% | 0.64x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 8 | TRX/USD | 0.291608 | 50.08 | -0.22% | 1.38x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 8.96236 | 49.30 | +0.33% | 0.30x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | CRV/USD | 0.17365 | 46.40 | +0.23% | 4.53x | STRONG 78/100 | HIGH 60/100 | Watch |
| 11 | XDG/USD | 0.0588729 | 45.62 | +0.40% | 0.19x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | INJ/USD | 6.089 | 41.50 | +0.31% | 1.40x | MODERATE 66/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004668 | 73.10 | +1.67% | 1.39x | 2155 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 2 | ETH/USD ⭐ | 1669.09 | 58.63 | +0.39% | 1.05x | 41794 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** BILL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

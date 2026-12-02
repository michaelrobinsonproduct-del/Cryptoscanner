# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:32:53.139952+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46817489483
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** d82ccef5c07fb28bfc97c9d24e982c8ac6f6d966 (atomic ledger/results publication)
**Ledger generation:** 2688 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02693 | 76.347 | 72.905 | +7.68% | -2.31% | 3.92x | 40.5 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | ETH/USD | 1671.69 | 75.106 | 59.200 | +0.60% | +0.18% | 3.62x | 0.1 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 401.12 | 73.900 | 72.489 | +3.34% | +0.84% | 0.72x | 11.7 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 60022.1 | 72.562 | 59.520 | +0.65% | +0.15% | 2.23x | 0.0 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.059473 | 60.986 | 61.503 | +1.35% | +0.40% | 0.75x | 0.1 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LINK/USD | 8.98748 | 59.770 | 58.899 | +0.92% | +0.24% | 0.97x | 5.1 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 43.24 | 56.539 | 56.453 | +0.98% | +0.09% | 0.96x | 2.3 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6702 | 53.412 | 56.236 | +0.43% | +0.16% | 0.64x | 1.5 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 182.4915 | 52.596 | 55.399 | +0.47% | +0.25% | 0.59x | 5.6 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.290293 | 41.503 | 47.704 | +0.70% | +0.05% | 0.35x | 0.5 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3607.6 | 40.228 | 37.667 | +0.51% | +0.26% | 1.13x | 0.6 | 2026-12-02T05:32:46.829289+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 72.905 | 0.02693 | -2.31% | 3.92x |
| 2 | XMR/USD | 72.489 | 401.12 | +0.84% | 0.72x |
| 3 | XDG/USD | 61.503 | 0.059473 | +0.40% | 0.75x |
| 4 | XBT/USD | 59.520 | 60022.1 | +0.15% | 2.23x |
| 5 | ETH/USD | 59.200 | 1671.69 | +0.18% | 3.62x |
| 6 | LINK/USD | 58.899 | 8.98748 | +0.24% | 0.97x |
| 7 | LTC/USD | 56.453 | 43.24 | +0.09% | 0.96x |
| 8 | SUI/USD | 56.236 | 0.6702 | +0.16% | 0.64x |
| 9 | TAO/USD | 55.399 | 182.4915 | +0.25% | 0.59x |
| 10 | TRX/USD | 47.704 | 0.290293 | +0.05% | 0.35x |
| 11 | XAUT/USD | 37.667 | 3607.6 | +0.26% | 1.13x |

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

- Persisted scans: 2688; predictions: 24364; observations: 1629704.
- Matured sampled outcomes across 1/6/24/48h: 66031; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 279 (sampled only; not a success-rate estimate).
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

**Writer:** 46817489483 · **Generation:** 2688 · **Legacy run:** 46817489483
**Main quote time:** 2026-12-02T05:32:53.139952+00:00 · **Legacy report time:** 2026-12-02T05:33:52.142006+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02693 | 76.35 | -2.31% | 3.92x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 2 | ETH/USD ⭐ | 1671.69 | 75.11 | +0.18% | 3.62x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 401.12 | 73.90 | +0.84% | 0.72x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD ⭐ | 60022.1 | 72.56 | +0.15% | 2.23x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD | 0.059473 | 60.99 | +0.40% | 0.75x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD | 8.98748 | 59.77 | +0.24% | 0.97x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 43.24 | 56.54 | +0.09% | 0.96x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.6702 | 53.41 | +0.16% | 0.64x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 182.4915 | 52.60 | +0.25% | 0.59x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.290293 | 41.50 | +0.05% | 0.35x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3607.6 | 40.23 | +0.26% | 1.13x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EVAA/USD | 14.267 | 75.18 | +7.63% | 1.45x | 10528 | STRONG 78/100 | VERY_HIGH 71/100 | Watch |
| 2 | SPACE/USD | 0.006296 | 69.62 | +1.27% | 9.54x | 4887 | STRONG 75/100 | EXTREME 89/100 | Do nothing |
| 3 | ETH/USD ⭐ | 1672.09 | 67.96 | +0.18% | 3.62x | 46632 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 60022 | 65.09 | +0.15% | 2.23x | 152551 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T09:54:44.405385+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47310134434
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** df99e37acf15829c8c5259acc9e372db34e94e44 (atomic ledger/results publication)
**Ledger generation:** 2982 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10262 | 95.102 | 90.745 | +9.21% | +1.25% | 0.81x | 18.5 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02359 | 74.784 | 66.482 | +8.96% | +2.74% | 0.46x | 21.2 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | BILL/USD | 0.004447 | 48.589 | 35.537 | +1.05% | -0.13% | 2.37x | 11.3 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XPL/USD | 0.04603 | 47.044 | 34.534 | +0.70% | -0.50% | 6.25x | 8.7 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 5 | RARE/USD | 0.0113 | 39.890 | 42.804 | +4.24% | +0.35% | 0.53x | 35.5 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | WIF/USD | 0.1357 | 24.749 | 28.446 | +0.52% | -0.37% | 0.81x | 14.8 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.090847 | 17.115 | 21.378 | +0.89% | +0.51% | 0.32x | 34.9 | 2026-12-04T09:54:41.445672+00:00 | Not calibrated | WEAK 29/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 90.745 | 0.10262 | +1.25% | 0.81x |
| 2 | STABLE/USD | 66.482 | 0.02359 | +2.74% | 0.46x |
| 3 | RARE/USD | 42.804 | 0.0113 | +0.35% | 0.53x |
| 4 | BILL/USD | 35.537 | 0.004447 | -0.13% | 2.37x |
| 5 | XPL/USD | 34.534 | 0.04603 | -0.50% | 6.25x |
| 6 | WIF/USD | 28.446 | 0.1357 | -0.37% | 0.81x |
| 7 | CAP/USD | 21.378 | 0.090847 | +0.51% | 0.32x |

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

- Persisted scans: 2982; predictions: 27213; observations: 1808999.
- Matured sampled outcomes across 1/6/24/48h: 74937; gap abstentions: 29737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47310134434 · **Generation:** 2982 · **Legacy run:** 47310134434
**Main quote time:** 2026-12-04T09:54:44.405385+00:00 · **Legacy report time:** 2026-12-04T09:55:44.244402+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10262 | 95.10 | +1.25% | 0.81x | STRONG 83/100 | HIGH 68/100 | Watch |
| 2 | STABLE/USD | 0.02359 | 74.78 | +2.74% | 0.46x | MODERATE 57/100 | EXTREME 87/100 | Do nothing |
| 3 | BILL/USD | 0.004447 | 48.59 | -0.13% | 2.37x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 4 | XPL/USD | 0.04603 | 47.04 | -0.50% | 6.25x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 5 | RARE/USD | 0.0113 | 39.89 | +0.35% | 0.53x | WEAK 35/100 | EXTREME 94/100 | Do nothing |
| 6 | WIF/USD | 0.1357 | 24.75 | -0.37% | 0.81x | WEAK 12/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | CAP/USD | 0.090847 | 17.11 | +0.51% | 0.32x | WEAK 29/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10283 | 93.64 | +3.28% | 1.16x | 50235 | STRONG 87/100 | VERY_HIGH 78/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

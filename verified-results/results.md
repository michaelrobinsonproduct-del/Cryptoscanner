# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T07:59:40.080056+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47293011348
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1a7106c5702d07714d6b98289f38ce3d1242ae15 (atomic ledger/results publication)
**Ledger generation:** 2971 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09849 | 78.847 | 81.564 | +4.81% | -0.90% | 1.18x | 14.2 | 2026-12-04T07:59:36.624548+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.601 | 44.279 | 35.420 | +1.44% | -1.23% | 11.04x | 15.0 | 2026-12-04T07:59:36.624548+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | STABLE/USD | 0.02255 | 18.878 | 40.922 | +4.16% | -2.78% | 0.19x | 40.0 | 2026-12-04T07:59:36.624548+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | TRIA/USD | 0.00252 | 2.952 | 15.852 | +0.44% | -1.22% | 0.32x | 35.8 | 2026-12-04T07:59:36.624548+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 81.564 | 0.09849 | -0.90% | 1.18x |
| 2 | STABLE/USD | 40.922 | 0.02255 | -2.78% | 0.19x |
| 3 | PIEVERSE/USD | 35.420 | 2.601 | -1.23% | 11.04x |
| 4 | TRIA/USD | 15.852 | 0.00252 | -1.22% | 0.32x |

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

- Persisted scans: 2971; predictions: 27136; observations: 1802300.
- Matured sampled outcomes across 1/6/24/48h: 74701; gap abstentions: 29619. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 402 (sampled only; not a success-rate estimate).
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

**Writer:** 47293011348 · **Generation:** 2971 · **Legacy run:** 47293011348
**Main quote time:** 2026-12-04T07:59:40.080056+00:00 · **Legacy report time:** 2026-12-04T08:00:38.165739+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09849 | 78.85 | -0.90% | 1.18x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 2 | PIEVERSE/USD | 2.601 | 44.28 | -1.23% | 11.04x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | STABLE/USD | 0.02255 | 18.88 | -2.78% | 0.19x | WEAK 0/100 | EXTREME 100/100 | Do nothing |
| 4 | TRIA/USD | 0.00252 | 2.95 | -1.22% | 0.32x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09792 | 87.71 | +0.33% | 1.43x | 53742 | STRONG 94/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

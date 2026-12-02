# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:24:04.797078+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46924427604
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 82bc873825dfd863a85368e3d2c92a0dc7e9416a (atomic ledger/results publication)
**Ledger generation:** 2750 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.027066 | 69.349 | 68.418 | +5.54% | -0.67% | 1.43x | 3.7 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | QNT/USD | 147.87 | 63.283 | 58.287 | +3.12% | +0.26% | 1.37x | 5.4 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRX/USD | 0.291523 | 59.923 | 46.821 | +1.13% | -0.03% | 2.32x | 0.8 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.07733 | 53.947 | 52.597 | +3.09% | +0.31% | 0.98x | 9.1 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XAUT/USD | 3634.2 | 51.685 | 41.898 | +1.25% | -0.09% | 2.02x | 0.3 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | MON/USD | 0.00885 | 50.468 | 51.166 | +2.67% | +1.15% | 0.36x | 22.6 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PAXG/USD | 3637.09 | 43.099 | 44.860 | +1.37% | -0.05% | 0.85x | 1.2 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | TAO/USD | 182.1843 | 42.396 | 47.946 | +0.30% | +0.33% | 0.28x | 7.5 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CSPR/USD | 0.001715 | 34.975 | 38.829 | +1.20% | +0.10% | 0.56x | 0.6 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.004448 | 32.911 | 34.250 | +0.57% | -0.11% | 0.92x | 2.3 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | VVV/USD | 25 | 30.596 | 38.943 | +0.30% | -0.17% | 0.25x | 5.2 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.8302 | 28.033 | 37.775 | +0.38% | -0.41% | 0.23x | 2.5 | 2026-12-02T16:23:57.061903+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 68.418 | 0.027066 | -0.67% | 1.43x |
| 2 | QNT/USD | 58.287 | 147.87 | +0.26% | 1.37x |
| 3 | CC/USD | 52.597 | 0.07733 | +0.31% | 0.98x |
| 4 | MON/USD | 51.166 | 0.00885 | +1.15% | 0.36x |
| 5 | TAO/USD | 47.946 | 182.1843 | +0.33% | 0.28x |
| 6 | TRX/USD | 46.821 | 0.291523 | -0.03% | 2.32x |
| 7 | PAXG/USD | 44.860 | 3637.09 | -0.05% | 0.85x |
| 8 | XAUT/USD | 41.898 | 3634.2 | -0.09% | 2.02x |
| 9 | VVV/USD | 38.943 | 25 | -0.17% | 0.25x |
| 10 | CSPR/USD | 38.829 | 0.001715 | +0.10% | 0.56x |
| 11 | UNI/USD | 37.775 | 4.8302 | -0.41% | 0.23x |
| 12 | PENGU/USD | 34.250 | 0.004448 | -0.11% | 0.92x |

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

- Persisted scans: 2750; predictions: 25066; observations: 1667586.
- Matured sampled outcomes across 1/6/24/48h: 68913; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46924427604 · **Generation:** 2750 · **Legacy run:** 46924427604
**Main quote time:** 2026-12-02T16:24:04.797078+00:00 · **Legacy report time:** 2026-12-02T16:24:58.221000+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.027066 | 69.35 | -0.67% | 1.43x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 2 | QNT/USD ⭐ | 147.87 | 63.28 | +0.26% | 1.37x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD | 0.291523 | 59.92 | -0.03% | 2.32x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.07733 | 53.95 | +0.31% | 0.98x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 5 | XAUT/USD | 3634.2 | 51.69 | -0.09% | 2.02x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | MON/USD | 0.00885 | 50.47 | +1.15% | 0.36x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | PAXG/USD | 3637.09 | 43.10 | -0.05% | 0.85x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | TAO/USD | 182.1843 | 42.40 | +0.33% | 0.28x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | CSPR/USD | 0.001715 | 34.97 | +0.10% | 0.56x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 10 | PENGU/USD | 0.004448 | 32.91 | -0.11% | 0.92x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | VVV/USD | 25 | 30.60 | -0.17% | 0.25x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 4.8302 | 28.03 | -0.41% | 0.23x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.09509 | 82.15 | +1.31% | 4.79x | 2991 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 2 | BILL/USD | 0.004788 | 81.59 | +5.14% | 2.56x | 2242 | STRONG 91/100 | VERY_HIGH 83/100 | Watch |
| 3 | SPACE/USD | 0.00698 | 78.03 | +1.71% | 1.48x | 4772 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 4 | QNT/USD ⭐ | 147.8 | 66.68 | +0.26% | 1.37x | 6221 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T09:41:44.123829+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50267483557
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bff88cc6d0a3ca8378b46773f7ea87c36c09b1d6 (atomic ledger/results publication)
**Ledger generation:** 4577 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BLESS/USD | 0.010017 | 82.673 | 59.309 | +10.31% | +1.67% | 8.29x | 43.2 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | DRV/USD | 0.35005 | 78.315 | 71.501 | +10.18% | +0.88% | 1.24x | 14.0 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | MON/USD | 0.00832 | 76.042 | 76.448 | +4.39% | -2.47% | 2.19x | 12.0 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10487 | 74.087 | 69.025 | +2.75% | +0.38% | 1.31x | 10.5 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0458668 | 71.351 | 56.621 | +0.53% | +0.26% | 2.34x | 0.0 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 63.7 | 70.928 | 66.755 | +1.90% | +0.19% | 1.32x | 3.1 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2515 | 55.950 | 59.148 | +0.97% | +0.67% | 0.34x | 5.3 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ICNT/USD | 0.5017 | 54.932 | 63.727 | +10.97% | -0.30% | 0.27x | 27.8 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | WLD/USD | 0.2227 | 53.650 | 46.398 | +0.63% | -0.22% | 1.84x | 4.5 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LINK/USD | 7.53123 | 50.339 | 59.723 | +1.10% | -0.07% | 0.09x | 3.5 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07425 | 47.997 | 48.893 | +1.45% | +0.05% | 0.88x | 1.3 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XMR/USD | 359.21 | 46.584 | 53.564 | +0.41% | -0.11% | 0.36x | 8.6 | 2026-12-18T09:41:36.379624+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.448 | 0.00832 | -2.47% | 2.19x |
| 2 | DRV/USD | 71.501 | 0.35005 | +0.88% | 1.24x |
| 3 | ALGO/USD | 69.025 | 0.10487 | +0.38% | 1.31x |
| 4 | HYPE/USD | 66.755 | 63.7 | +0.19% | 1.32x |
| 5 | ICNT/USD | 63.727 | 0.5017 | -0.30% | 0.27x |
| 6 | LINK/USD | 59.723 | 7.53123 | -0.07% | 0.09x |
| 7 | BLESS/USD | 59.309 | 0.010017 | +1.67% | 8.29x |
| 8 | NEAR/USD | 59.148 | 2.2515 | +0.67% | 0.34x |
| 9 | XDG/USD | 56.621 | 0.0458668 | +0.26% | 2.34x |
| 10 | XMR/USD | 53.564 | 359.21 | -0.11% | 0.36x |
| 11 | CC/USD | 48.893 | 0.07425 | +0.05% | 0.88x |
| 12 | WLD/USD | 46.398 | 0.2227 | -0.22% | 1.84x |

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

- Persisted scans: 4577; predictions: 44793; observations: 2766123.
- Matured sampled outcomes across 1/6/24/48h: 133952; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50267483557 · **Generation:** 4577 · **Legacy run:** 50267483557
**Main quote time:** 2026-12-18T09:41:44.123829+00:00 · **Legacy report time:** 2026-12-18T09:42:16.035725+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD ⭐ | 0.010017 | 82.67 | +1.67% | 8.29x | STRONG 91/100 | VERY_HIGH 82/100 | Watch |
| 2 | DRV/USD | 0.35005 | 78.31 | +0.88% | 1.24x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 3 | MON/USD | 0.00832 | 76.04 | -2.47% | 2.19x | MODERATE 63/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | ALGO/USD ⭐ | 0.10487 | 74.09 | +0.38% | 1.31x | STRONG 87/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0458668 | 71.35 | +0.26% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 63.7 | 70.93 | +0.19% | 1.32x | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2515 | 55.95 | +0.67% | 0.34x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | ICNT/USD | 0.5017 | 54.93 | -0.30% | 0.27x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 9 | WLD/USD | 0.2227 | 53.65 | -0.22% | 1.84x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | LINK/USD | 7.53123 | 50.34 | -0.07% | 0.09x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | CC/USD | 0.07425 | 48.00 | +0.05% | 0.88x | WEAK 44/100 | HIGH 62/100 | Watch |
| 12 | XMR/USD | 359.21 | 46.58 | -0.11% | 0.36x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD ⭐ | 0.009956 | 86.55 | +1.67% | 8.29x | 4310 | STRONG 93/100 | VERY_HIGH 82/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.7 | 73.56 | +0.19% | 1.32x | 15965 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10459 | 69.15 | +0.38% | 1.31x | 11639 | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0458566 | 62.08 | +0.26% | 2.34x | 8821 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** BLESS/USD, ALGO/USD, XDG/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

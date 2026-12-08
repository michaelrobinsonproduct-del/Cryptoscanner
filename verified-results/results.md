# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:54:12.931742+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48158173457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b4d1a788f0fa4073f049e8771791076a50341ef (atomic ledger/results publication)
**Ledger generation:** 3452 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.84 | 103.482 | 95.302 | +7.92% | +0.36% | 1.64x | 9.4 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 59.71 | 92.293 | 76.706 | +3.34% | +0.12% | 2.77x | 3.4 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0489926 | 76.468 | 61.221 | +0.93% | +0.05% | 3.36x | 0.6 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5927 | 70.379 | 54.872 | +0.68% | +0.10% | 3.77x | 1.7 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 757.42 | 68.963 | 68.601 | +2.41% | -0.50% | 1.28x | 6.5 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.749e-06 | 68.726 | 75.181 | +4.43% | +0.21% | 0.25x | 5.3 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79056 | 65.597 | 58.282 | +0.48% | -0.14% | 1.80x | 0.1 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 35.29 | 62.507 | 58.779 | +0.74% | +0.23% | 1.26x | 2.8 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SOL/USD | 59.98 | 59.390 | 64.589 | +1.49% | +0.03% | 0.46x | 1.7 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.268492 | 42.531 | 42.281 | +0.98% | +0.05% | 1.00x | 2.5 | 2026-12-08T20:54:05.759997+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.302 | 340.84 | +0.36% | 1.64x |
| 2 | HYPE/USD | 76.706 | 59.71 | +0.12% | 2.77x |
| 3 | PEPE/USD | 75.181 | 3.749e-06 | +0.21% | 0.25x |
| 4 | ZEC/USD | 68.601 | 757.42 | -0.50% | 1.28x |
| 5 | SOL/USD | 64.589 | 59.98 | +0.03% | 0.46x |
| 6 | XDG/USD | 61.221 | 0.0489926 | +0.05% | 3.36x |
| 7 | LTC/USD | 58.779 | 35.29 | +0.23% | 1.26x |
| 8 | XRP/USD | 58.282 | 0.79056 | -0.14% | 1.80x |
| 9 | SUI/USD | 54.872 | 0.5927 | +0.10% | 3.77x |
| 10 | TRX/USD | 42.281 | 0.268492 | +0.05% | 1.00x |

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

- Persisted scans: 3452; predictions: 32342; observations: 2093185.
- Matured sampled outcomes across 1/6/24/48h: 91891; gap abstentions: 34902. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48158173457 · **Generation:** 3452 · **Legacy run:** 48158173457
**Main quote time:** 2026-12-08T20:54:12.931742+00:00 · **Legacy report time:** 2026-12-08T20:54:48.503872+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 340.84 | 103.48 | +0.36% | 1.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.71 | 92.29 | +0.12% | 2.77x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0489926 | 76.47 | +0.05% | 3.36x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5927 | 70.38 | +0.10% | 3.77x | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 757.42 | 68.96 | -0.50% | 1.28x | WEAK 44/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.749e-06 | 68.73 | +0.21% | 0.25x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.79056 | 65.60 | -0.14% | 1.80x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 35.29 | 62.51 | +0.23% | 1.26x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | SOL/USD | 59.98 | 59.39 | +0.03% | 0.46x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.268492 | 42.53 | +0.05% | 1.00x | WEAK 41/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 59.7 | 95.97 | +0.12% | 2.77x | 13392 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 340.84 | 88.63 | +0.36% | 1.64x | 11427 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

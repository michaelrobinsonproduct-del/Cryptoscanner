# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T18:23:00.828528+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46713393469
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** f892cc47f99ffcea07e803a56505fa90e7abef1c (atomic ledger/results publication)
**Ledger generation:** 2621 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2835 | 102.113 | 85.288 | +4.65% | +0.36% | 3.63x | 4.6 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BILL/USD | 0.004439 | 83.360 | 66.798 | +7.64% | +0.84% | 2.24x | 18.0 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1082 | 82.424 | 75.329 | +4.24% | +0.37% | 1.52x | 9.3 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 60377.5 | 79.394 | 64.862 | +1.41% | +0.10% | 2.40x | 0.0 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1678.25 | 76.325 | 61.185 | +0.89% | +0.03% | 4.84x | 0.1 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.94932 | 75.485 | 60.469 | +0.79% | +0.00% | 2.71x | 0.1 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1439 | 75.080 | 79.405 | +8.28% | +0.71% | 0.21x | 34.8 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | WLFI/USD | 0.01446 | 72.896 | 71.352 | +10.55% | -0.07% | 1.19x | 20.7 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | VVV/USD | 24.977 | 69.000 | 65.712 | +2.47% | +0.18% | 1.24x | 7.6 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SKY/USD | 0.05228 | 68.987 | 66.770 | +4.92% | -0.38% | 1.41x | 7.6 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SOL/USD | 72.95 | 66.443 | 58.757 | +0.63% | +0.08% | 1.73x | 1.4 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZEC/USD | 858.71 | 65.248 | 65.582 | +1.86% | +0.90% | 0.52x | 4.9 | 2026-12-01T18:22:52.893953+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 85.288 | 3.2835 | +0.36% | 3.63x |
| 2 | XTEN/USD | 79.405 | 0.1439 | +0.71% | 0.21x |
| 3 | ENA/USD | 75.329 | 0.1082 | +0.37% | 1.52x |
| 4 | WLFI/USD | 71.352 | 0.01446 | -0.07% | 1.19x |
| 5 | BILL/USD | 66.798 | 0.004439 | +0.84% | 2.24x |
| 6 | SKY/USD | 66.770 | 0.05228 | -0.38% | 1.41x |
| 7 | VVV/USD | 65.712 | 24.977 | +0.18% | 1.24x |
| 8 | ZEC/USD | 65.582 | 858.71 | +0.90% | 0.52x |
| 9 | XBT/USD | 64.862 | 60377.5 | +0.10% | 2.40x |
| 10 | ETH/USD | 61.185 | 1678.25 | +0.03% | 4.84x |
| 11 | XRP/USD | 60.469 | 0.94932 | +0.00% | 2.71x |
| 12 | SOL/USD | 58.757 | 72.95 | +0.08% | 1.73x |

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

- Persisted scans: 2621; predictions: 23648; observations: 1588767.
- Matured sampled outcomes across 1/6/24/48h: 63119; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 215 (sampled only; not a success-rate estimate).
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

**Writer:** 46713393469 · **Generation:** 2621 · **Legacy run:** 46713393469
**Main quote time:** 2026-12-01T18:23:00.828528+00:00 · **Legacy report time:** 2026-12-01T18:24:01.476444+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2835 | 102.11 | +0.36% | 3.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD | 0.004439 | 83.36 | +0.84% | 2.24x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1082 | 82.42 | +0.37% | 1.52x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 60377.5 | 79.39 | +0.10% | 2.40x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1678.25 | 76.33 | +0.03% | 4.84x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD | 0.94932 | 75.48 | +0.00% | 2.71x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | XTEN/USD | 0.1439 | 75.08 | +0.71% | 0.21x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 8 | WLFI/USD | 0.01446 | 72.90 | -0.07% | 1.19x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 9 | VVV/USD ⭐ | 24.977 | 69.00 | +0.18% | 1.24x | STRONG 70/100 | HIGH 62/100 | Watch |
| 10 | SKY/USD | 0.05228 | 68.99 | -0.38% | 1.41x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 11 | SOL/USD | 72.95 | 66.44 | +0.08% | 1.73x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | ZEC/USD | 858.71 | 65.25 | +0.90% | 0.52x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2835 | 94.09 | +0.36% | 3.63x | 19640 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1082 | 85.38 | +0.37% | 1.52x | 5120 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.149959 | 75.18 | +0.05% | 3.21x | 8016 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 60384.4 | 74.94 | +0.10% | 2.40x | 176594 | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 24.977 | 67.83 | +0.18% | 1.24x | 9020 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.6801 | 67.54 | +0.15% | 1.36x | 6521 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, ENA/USD, XBT/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

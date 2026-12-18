# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T09:56:29.759379+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50269906419
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 986826b8364506467ab6155cfcbd56e5fcbee408 (atomic ledger/results publication)
**Ledger generation:** 4578 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.35468 | 92.883 | 69.045 | +11.64% | +1.77% | 6.42x | 19.5 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.0083 | 81.119 | 68.711 | +4.14% | +0.24% | 2.12x | 24.1 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 63.46 | 78.358 | 64.850 | +1.52% | -0.30% | 5.21x | 1.6 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10385 | 73.511 | 63.425 | +1.75% | -0.98% | 10.01x | 7.7 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.4975 | 62.510 | 69.626 | +10.04% | -0.84% | 0.71x | 16.0 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07445 | 62.418 | 51.023 | +1.72% | +0.24% | 2.02x | 1.3 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2229 | 59.150 | 44.821 | +0.72% | -0.13% | 3.55x | 9.0 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 7.51596 | 58.502 | 58.036 | +0.90% | -0.21% | 1.15x | 3.7 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AUD/USD | 0.64653 | 56.048 | 41.048 | +0.30% | +0.00% | 2.79x | 0.8 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2406 | 52.499 | 55.487 | +0.48% | -0.52% | 0.96x | 5.8 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | VVV/USD | 26.218 | 47.850 | 45.675 | +0.51% | -0.95% | 1.69x | 8.4 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TRX/USD | 0.280466 | 44.459 | 46.663 | +0.81% | -0.08% | 0.82x | 0.0 | 2026-12-18T09:56:21.008532+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ICNT/USD | 69.626 | 0.4975 | -0.84% | 0.71x |
| 2 | DRV/USD | 69.045 | 0.35468 | +1.77% | 6.42x |
| 3 | MON/USD | 68.711 | 0.0083 | +0.24% | 2.12x |
| 4 | HYPE/USD | 64.850 | 63.46 | -0.30% | 5.21x |
| 5 | ALGO/USD | 63.425 | 0.10385 | -0.98% | 10.01x |
| 6 | LINK/USD | 58.036 | 7.51596 | -0.21% | 1.15x |
| 7 | NEAR/USD | 55.487 | 2.2406 | -0.52% | 0.96x |
| 8 | CC/USD | 51.023 | 0.07445 | +0.24% | 2.02x |
| 9 | TRX/USD | 46.663 | 0.280466 | -0.08% | 0.82x |
| 10 | VVV/USD | 45.675 | 26.218 | -0.95% | 1.69x |
| 11 | WLD/USD | 44.821 | 0.2229 | -0.13% | 3.55x |
| 12 | AUD/USD | 41.048 | 0.64653 | +0.00% | 2.79x |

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

- Persisted scans: 4578; predictions: 44805; observations: 2766723.
- Matured sampled outcomes across 1/6/24/48h: 134000; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50269906419 · **Generation:** 4578 · **Legacy run:** 50269906419
**Main quote time:** 2026-12-18T09:56:29.759379+00:00 · **Legacy report time:** 2026-12-18T09:57:01.819146+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.35468 | 92.88 | +1.77% | 6.42x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.0083 | 81.12 | +0.24% | 2.12x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 3 | HYPE/USD | 63.46 | 78.36 | -0.30% | 5.21x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | ALGO/USD | 0.10385 | 73.51 | -0.98% | 10.01x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | ICNT/USD | 0.4975 | 62.51 | -0.84% | 0.71x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 6 | CC/USD ⭐ | 0.07445 | 62.42 | +0.24% | 2.02x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | WLD/USD | 0.2229 | 59.15 | -0.13% | 3.55x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 7.51596 | 58.50 | -0.21% | 1.15x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | AUD/USD | 0.64653 | 56.05 | +0.00% | 2.79x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.2406 | 52.50 | -0.52% | 0.96x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | VVV/USD | 26.218 | 47.85 | -0.95% | 1.69x | WEAK 44/100 | HIGH 61/100 | Watch |
| 12 | TRX/USD | 0.280466 | 44.46 | -0.08% | 0.82x | WEAK 27/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0083 | 88.28 | +0.24% | 2.12x | 11073 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.35472 | 78.97 | +1.77% | 6.42x | 1846 | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.07451 | 63.86 | +0.24% | 2.02x | 7302 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DRV/USD, MON/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:04:34.533187+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48694569017
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 475f4e1c178a6f46b54e139da525a99a2b0b973a (atomic ledger/results publication)
**Ledger generation:** 3745 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 349.54 | 73.559 | 57.292 | +1.77% | +0.38% | 2.43x | 10.6 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04394 | 67.973 | 63.136 | +4.27% | +0.74% | 1.11x | 16.0 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09874 | 67.235 | 67.763 | +2.26% | -0.81% | 1.35x | 6.1 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 58.3 | 62.188 | 58.370 | +0.60% | +0.14% | 1.31x | 1.7 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.6335 | 59.080 | 55.945 | +0.57% | -0.09% | 1.36x | 6.1 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 36.54 | 58.042 | 62.168 | +1.42% | -0.14% | 0.66x | 5.5 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 47141 | 56.851 | 58.932 | +0.56% | +0.14% | 0.72x | 0.0 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1454.99 | 53.083 | 57.335 | +0.47% | +0.24% | 0.46x | 1.9 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.12517 | 48.558 | 43.528 | +0.72% | +0.01% | 1.50x | 4.8 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | UNI/USD | 3.7557 | 47.427 | 40.632 | +0.71% | -0.17% | 1.76x | 1.9 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0474034 | 47.331 | 50.506 | +1.08% | +0.08% | 0.64x | 0.2 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5776 | 47.259 | 56.391 | +1.30% | +0.00% | 0.09x | 3.5 | 2026-12-11T02:04:25.605266+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 67.763 | 0.09874 | -0.81% | 1.35x |
| 2 | STRK/USD | 63.136 | 0.04394 | +0.74% | 1.11x |
| 3 | LTC/USD | 62.168 | 36.54 | -0.14% | 0.66x |
| 4 | XBT/USD | 58.932 | 47141 | +0.14% | 0.72x |
| 5 | SOL/USD | 58.370 | 58.3 | +0.14% | 1.31x |
| 6 | ETH/USD | 57.335 | 1454.99 | +0.24% | 0.46x |
| 7 | XMR/USD | 57.292 | 349.54 | +0.38% | 2.43x |
| 8 | SUI/USD | 56.391 | 0.5776 | +0.00% | 0.09x |
| 9 | NEAR/USD | 55.945 | 2.6335 | -0.09% | 1.36x |
| 10 | XDG/USD | 50.506 | 0.0474034 | +0.08% | 0.64x |
| 11 | ADA/USD | 43.528 | 0.12517 | +0.01% | 1.50x |
| 12 | UNI/USD | 40.632 | 3.7557 | -0.17% | 1.76x |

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

- Persisted scans: 3745; predictions: 35202; observations: 2267384.
- Matured sampled outcomes across 1/6/24/48h: 100102; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 658 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48694569017 · **Generation:** 3745 · **Legacy run:** 48694569017
**Main quote time:** 2026-12-11T02:04:34.533187+00:00 · **Legacy report time:** 2026-12-11T02:05:10.972014+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 349.54 | 73.56 | +0.38% | 2.43x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04394 | 67.97 | +0.74% | 1.11x | STRONG 74/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.09874 | 67.24 | -0.81% | 1.35x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 58.3 | 62.19 | +0.14% | 1.31x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.6335 | 59.08 | -0.09% | 1.36x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD ⭐ | 36.54 | 58.04 | -0.14% | 0.66x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 7 | XBT/USD | 47141 | 56.85 | +0.14% | 0.72x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1454.99 | 53.08 | +0.24% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.12517 | 48.56 | +0.01% | 1.50x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 10 | UNI/USD | 3.7557 | 47.43 | -0.17% | 1.76x | WEAK 44/100 | HIGH 66/100 | Watch |
| 11 | XDG/USD | 0.0474034 | 47.33 | +0.08% | 0.64x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5776 | 47.26 | +0.00% | 0.09x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04406 | 82.57 | +1.43% | 1.39x | 7085 | STRONG 86/100 | HIGH 67/100 | Watch |
| 2 | APE/USD | 0.0525 | 63.40 | +0.54% | 1.55x | 6562 | STRONG 72/100 | HIGH 66/100 | Watch |
| 3 | LTC/USD ⭐ | 36.49 | 62.93 | +0.11% | 1.19x | 13727 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | XMR/USD ⭐ | 349.54 | 62.16 | +0.33% | 2.46x | 7573 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.6352 | 53.25 | +0.14% | 1.58x | 14980 | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | FET/USD | 0.0879 | 52.58 | +0.46% | 1.20x | 5759 | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XMR/USD, STRK/USD, NEAR/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

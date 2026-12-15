# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:58:33.267884+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49656940211
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c387c4572901aa78b795e01d55683e55a5fcbd35 (atomic ledger/results publication)
**Ledger generation:** 4299 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.416 | 107.611 | 90.572 | +8.81% | +0.41% | 10.06x | 8.1 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09995 | 97.833 | 94.994 | +9.84% | -0.12% | 1.34x | 10.0 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.6276 | 91.608 | 79.918 | +11.92% | +1.61% | 1.36x | 3.7 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 7.03768 | 83.686 | 68.537 | +2.15% | +0.03% | 4.32x | 3.0 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 115.26 | 82.061 | 70.751 | +3.66% | +0.00% | 2.13x | 5.2 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04482 | 81.839 | 75.009 | +5.88% | -0.09% | 1.73x | 20.1 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.18 | 79.409 | 80.177 | +3.71% | -0.44% | 1.14x | 1.6 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DRV/USD | 0.3082 | 71.227 | 74.302 | +8.10% | +0.25% | 0.57x | 5.2 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | TAO/USD | 145.1301 | 71.045 | 56.454 | +0.55% | -0.08% | 4.46x | 4.8 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 39.92 | 67.769 | 59.225 | +0.78% | +0.00% | 1.85x | 2.5 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 11 | CRV/USD | 0.12259 | 62.528 | 64.008 | +5.15% | -0.72% | 1.21x | 17.1 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.3492 | 61.773 | 70.280 | +2.33% | -0.33% | 0.31x | 2.1 | 2026-12-15T21:58:26.704763+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.994 | 0.09995 | -0.12% | 1.34x |
| 2 | VVV/USD | 90.572 | 23.416 | +0.41% | 10.06x |
| 3 | HYPE/USD | 80.177 | 63.18 | -0.44% | 1.14x |
| 4 | PEARL/USD | 79.918 | 1.6276 | +1.61% | 1.36x |
| 5 | STRK/USD | 75.009 | 0.04482 | -0.09% | 1.73x |
| 6 | DRV/USD | 74.302 | 0.3082 | +0.25% | 0.57x |
| 7 | QNT/USD | 70.751 | 115.26 | +0.00% | 2.13x |
| 8 | NEAR/USD | 70.280 | 2.3492 | -0.33% | 0.31x |
| 9 | LINK/USD | 68.537 | 7.03768 | +0.03% | 4.32x |
| 10 | CRV/USD | 64.008 | 0.12259 | -0.72% | 1.21x |
| 11 | LTC/USD | 59.225 | 39.92 | +0.00% | 1.85x |
| 12 | TAO/USD | 56.454 | 145.1301 | -0.08% | 4.46x |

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

- Persisted scans: 4299; predictions: 41500; observations: 2599631.
- Matured sampled outcomes across 1/6/24/48h: 122669; gap abstentions: 38463. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49656940211 · **Generation:** 4299 · **Legacy run:** 49656940211
**Main quote time:** 2026-12-15T21:58:33.267884+00:00 · **Legacy report time:** 2026-12-15T21:59:00.967267+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.416 | 107.61 | +0.41% | 10.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.09995 | 97.83 | -0.12% | 1.34x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.6276 | 91.61 | +1.61% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 7.03768 | 83.69 | +0.03% | 4.32x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD | 115.26 | 82.06 | +0.00% | 2.13x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | STRK/USD | 0.04482 | 81.84 | -0.09% | 1.73x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 7 | HYPE/USD | 63.18 | 79.41 | -0.44% | 1.14x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 8 | DRV/USD | 0.3082 | 71.23 | +0.25% | 0.57x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 9 | TAO/USD | 145.1301 | 71.05 | -0.08% | 4.46x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 39.92 | 67.77 | +0.00% | 1.85x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 11 | CRV/USD | 0.12259 | 62.53 | -0.72% | 1.21x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 12 | NEAR/USD | 2.3492 | 61.77 | -0.33% | 0.31x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.397 | 97.45 | +0.41% | 10.06x | 9757 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD ⭐ | 1.6309 | 80.35 | +1.61% | 1.36x | 7814 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T02:42:02.341448+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53076627442
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e647fc93fe35221d84abde208f97d49c629d5d77 (atomic ledger/results publication)
**Ledger generation:** 6109 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006454 | 97.422 | 69.623 | +7.91% | +2.85% | 2.35x | 12.4 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | STRONG 99/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.13864 | 62.467 | 55.045 | +3.20% | +0.60% | 1.44x | 10.1 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 34.829 | 61.201 | 52.670 | +0.26% | +0.30% | 1.70x | 8.3 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.18 | 58.052 | 56.288 | +0.29% | +0.00% | 1.18x | 1.4 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 153.92 | 57.536 | 61.515 | +0.93% | +0.39% | 0.41x | 0.0 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2487 | 54.525 | 47.215 | +2.56% | +0.77% | 1.35x | 4.0 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 7 | SOL/USD | 59.97 | 53.408 | 56.979 | +0.40% | +0.37% | 0.46x | 1.7 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5513 | 52.506 | 56.898 | +0.40% | +0.35% | 0.39x | 1.8 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.74069 | 51.480 | 56.752 | +0.26% | +0.01% | 0.47x | 0.1 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TON/USD | 0.693 | 47.540 | 29.637 | +0.29% | +0.58% | 13.40x | 14.5 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2308 | 44.412 | 51.374 | +2.31% | -0.13% | 0.37x | 4.3 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.8252 | 42.848 | 46.931 | +0.71% | +0.33% | 0.43x | 5.0 | 2027-01-01T02:41:54.351984+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 69.623 | 0.006454 | +2.85% | 2.35x |
| 2 | TAO/USD | 61.515 | 153.92 | +0.39% | 0.41x |
| 3 | SOL/USD | 56.979 | 59.97 | +0.37% | 0.46x |
| 4 | SUI/USD | 56.898 | 0.5513 | +0.35% | 0.39x |
| 5 | XRP/USD | 56.752 | 0.74069 | +0.01% | 0.47x |
| 6 | HYPE/USD | 56.288 | 70.18 | +0.00% | 1.18x |
| 7 | ONDO/USD | 55.045 | 0.13864 | +0.60% | 1.44x |
| 8 | VVV/USD | 52.670 | 34.829 | +0.30% | 1.70x |
| 9 | WLD/USD | 51.374 | 0.2308 | -0.13% | 0.37x |
| 10 | TIA/USD | 47.215 | 0.2487 | +0.77% | 1.35x |
| 11 | UNI/USD | 46.931 | 4.8252 | +0.33% | 0.43x |
| 12 | TON/USD | 29.637 | 0.693 | +0.58% | 13.40x |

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

- Persisted scans: 6109; predictions: 59213; observations: 3689497.
- Matured sampled outcomes across 1/6/24/48h: 183368; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1354 (sampled only; not a success-rate estimate).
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

**Writer:** 53076627442 · **Generation:** 6109 · **Legacy run:** 53076627442
**Main quote time:** 2027-01-01T02:42:02.341448+00:00 · **Legacy report time:** 2027-01-01T02:42:52.278395+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006454 | 97.42 | +2.85% | 2.35x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.13864 | 62.47 | +0.60% | 1.44x | STRONG 81/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 34.829 | 61.20 | +0.30% | 1.70x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 70.18 | 58.05 | +0.00% | 1.18x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD | 153.92 | 57.54 | +0.39% | 0.41x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | TIA/USD ⭐ | 0.2487 | 54.53 | +0.77% | 1.35x | STRONG 82/100 | HIGH 67/100 | Watch |
| 7 | SOL/USD | 59.97 | 53.41 | +0.37% | 0.46x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5513 | 52.51 | +0.35% | 0.39x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.74069 | 51.48 | +0.01% | 0.47x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | TON/USD | 0.693 | 47.54 | +0.58% | 13.40x | STRONG 74/100 | HIGH 66/100 | Watch |
| 11 | WLD/USD | 0.2308 | 44.41 | -0.13% | 0.37x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | UNI/USD | 4.8252 | 42.85 | +0.33% | 0.43x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006426 | 89.56 | +2.85% | 2.35x | 3372 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.13864 | 69.19 | +0.60% | 1.44x | 8675 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2487 | 64.12 | +0.77% | 1.35x | 2664 | STRONG 87/100 | HIGH 67/100 | Watch |
| 4 | XDG/USD | 0.0461782 | 49.49 | +0.12% | 1.06x | 6050 | MODERATE 50/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DRIFT/USD, ONDO/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

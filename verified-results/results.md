# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T03:31:57.487490+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46568901003
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6a1cfd993b86f69ca80352a740fc661852d3f7b0 (atomic ledger/results publication)
**Ledger generation:** 2532 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.118 | 108.655 | 95.593 | +7.15% | -0.39% | 2.95x | 8.8 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3038 | 104.465 | 89.677 | +5.30% | -0.04% | 3.08x | 4.9 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002966 | 93.144 | 85.362 | +5.82% | -0.17% | 1.86x | 10.1 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.787e-06 | 90.121 | 74.447 | +5.19% | +2.43% | 1.35x | 10.6 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.08791 | 77.330 | 66.998 | +5.31% | -0.38% | 2.22x | 13.7 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ETH/USD | 1703.46 | 68.572 | 71.794 | +2.40% | +0.17% | 0.59x | 0.1 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6842 | 68.419 | 69.228 | +2.24% | +0.24% | 0.80x | 2.9 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 9.43669 | 65.580 | 71.415 | +2.57% | +0.41% | 0.21x | 3.2 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.8005 | 63.780 | 73.512 | +7.35% | -0.39% | 0.22x | 16.3 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SOL/USD | 73.86 | 61.468 | 66.875 | +1.89% | +0.15% | 0.38x | 2.7 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.9571 | 58.633 | 65.729 | +1.61% | +0.08% | 0.25x | 1.2 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0602294 | 58.538 | 65.865 | +1.59% | +0.01% | 0.26x | 0.6 | 2026-12-01T03:31:50.968492+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.593 | 26.118 | -0.39% | 2.95x |
| 2 | NEAR/USD | 89.677 | 3.3038 | -0.04% | 3.08x |
| 3 | PUMP/USD | 85.362 | 0.002966 | -0.17% | 1.86x |
| 4 | PEPE/USD | 74.447 | 3.787e-06 | +2.43% | 1.35x |
| 5 | TRUMP/USD | 73.512 | 0.8005 | -0.39% | 0.22x |
| 6 | ETH/USD | 71.794 | 1703.46 | +0.17% | 0.59x |
| 7 | LINK/USD | 71.415 | 9.43669 | +0.41% | 0.21x |
| 8 | SUI/USD | 69.228 | 0.6842 | +0.24% | 0.80x |
| 9 | USELESS/USD | 66.998 | 0.08791 | -0.38% | 2.22x |
| 10 | SOL/USD | 66.875 | 73.86 | +0.15% | 0.38x |
| 11 | XDG/USD | 65.865 | 0.0602294 | +0.01% | 0.26x |
| 12 | XRP/USD | 65.729 | 0.9571 | +0.08% | 0.25x |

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

- Persisted scans: 2532; predictions: 22580; observations: 1534465.
- Matured sampled outcomes across 1/6/24/48h: 59364; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46568901003 · **Generation:** 2532 · **Legacy run:** 46568901003
**Main quote time:** 2026-12-01T03:31:57.487490+00:00 · **Legacy report time:** 2026-12-01T03:33:04.215318+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.118 | 108.65 | -0.39% | 2.95x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 3.3038 | 104.46 | -0.04% | 3.08x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.002966 | 93.14 | -0.17% | 1.86x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.787e-06 | 90.12 | +2.43% | 1.35x | STRONG 95/100 | HIGH 61/100 | Watch |
| 5 | USELESS/USD | 0.08791 | 77.33 | -0.38% | 2.22x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 6 | ETH/USD | 1703.46 | 68.57 | +0.17% | 0.59x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.6842 | 68.42 | +0.24% | 0.80x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 9.43669 | 65.58 | +0.41% | 0.21x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRUMP/USD | 0.8005 | 63.78 | -0.39% | 0.22x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SOL/USD | 73.86 | 61.47 | +0.15% | 0.38x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.9571 | 58.63 | +0.08% | 0.25x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0602294 | 58.54 | +0.01% | 0.26x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.797e-06 | 86.76 | +2.43% | 1.35x | 5609 | STRONG 93/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

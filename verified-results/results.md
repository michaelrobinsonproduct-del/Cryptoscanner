# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T13:36:31.926901+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47344283283
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c3a93169bc1e4a8750bf262363e7e63aecd8729c (atomic ledger/results publication)
**Ledger generation:** 3004 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.974 | 82.079 | 58.581 | +1.35% | +1.70% | 3.80x | 11.7 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10267 | 81.899 | 92.683 | +9.26% | -1.07% | 0.46x | 14.6 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | STRK/USD | 0.03468 | 54.005 | 53.756 | +1.46% | +0.20% | 0.93x | 23.0 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.6867 | 51.336 | 58.968 | +4.78% | +0.32% | 0.08x | 15.3 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | MEGA/USD | 0.03825 | 50.501 | 48.892 | +3.86% | +1.19% | 0.56x | 18.3 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.284326 | 49.400 | 50.607 | +0.70% | +0.17% | 0.79x | 0.8 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002624 | 44.459 | 44.864 | +1.08% | +0.80% | 0.56x | 15.3 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SPX/USD | 0.2673 | 40.672 | 27.223 | +0.49% | +0.79% | 1.95x | 18.8 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DCR/USD | 9.875 | 32.021 | 36.021 | +0.74% | +0.06% | 0.57x | 1.0 | 2026-12-04T13:36:23.519711+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.683 | 0.10267 | -1.07% | 0.46x |
| 2 | PIEVERSE/USD | 58.968 | 2.6867 | +0.32% | 0.08x |
| 3 | VVV/USD | 58.581 | 22.974 | +1.70% | 3.80x |
| 4 | STRK/USD | 53.756 | 0.03468 | +0.20% | 0.93x |
| 5 | TRX/USD | 50.607 | 0.284326 | +0.17% | 0.79x |
| 6 | MEGA/USD | 48.892 | 0.03825 | +1.19% | 0.56x |
| 7 | PUMP/USD | 44.864 | 0.002624 | +0.80% | 0.56x |
| 8 | DCR/USD | 36.021 | 9.875 | +0.06% | 0.57x |
| 9 | SPX/USD | 27.223 | 0.2673 | +0.79% | 1.95x |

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

- Persisted scans: 3004; predictions: 27385; observations: 1822213.
- Matured sampled outcomes across 1/6/24/48h: 75302; gap abstentions: 29958. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47344283283 · **Generation:** 3004 · **Legacy run:** 47344283283
**Main quote time:** 2026-12-04T13:36:31.926901+00:00 · **Legacy report time:** 2026-12-04T13:37:00.064170+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.974 | 82.08 | +1.70% | 3.80x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ALGO/USD | 0.10267 | 81.90 | -1.07% | 0.46x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 3 | STRK/USD | 0.03468 | 54.01 | +0.20% | 0.93x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 4 | PIEVERSE/USD | 2.6867 | 51.34 | +0.32% | 0.08x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 5 | MEGA/USD | 0.03825 | 50.50 | +1.19% | 0.56x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 6 | TRX/USD | 0.284326 | 49.40 | +0.17% | 0.79x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 7 | PUMP/USD | 0.002624 | 44.46 | +0.80% | 0.56x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | SPX/USD | 0.2673 | 40.67 | +0.79% | 1.95x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 9 | DCR/USD | 9.875 | 32.02 | +0.06% | 0.57x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.103 | 73.13 | +1.70% | 3.80x | 12258 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GBP/USD | 1.30036 | 62.82 | +0.43% | 3.81x | 31927 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

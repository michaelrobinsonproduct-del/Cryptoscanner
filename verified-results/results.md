# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T13:03:06.355844+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52299239991
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 97cadcaa68e337d264fd44a6a50c504335eddcd9 (atomic ledger/results publication)
**Ledger generation:** 5671 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4054 | 81.855 | 62.772 | +5.59% | +0.82% | 2.66x | 17.8 | 2026-12-28T13:03:02.414312+00:00 | Not calibrated | STRONG 91/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 32.436 | 63.335 | 51.548 | +0.77% | -0.64% | 3.05x | 4.3 | 2026-12-28T13:03:02.414312+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10352 | 58.388 | 45.742 | +1.28% | -0.47% | 7.32x | 13.5 | 2026-12-28T13:03:02.414312+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00038224 | 49.671 | 56.176 | +8.10% | -0.61% | 0.65x | 40.1 | 2026-12-28T13:03:02.414312+00:00 | Not calibrated | WEAK 15/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | GWEI/USD | 0.016866 | 29.433 | 34.930 | +2.13% | +0.23% | 0.34x | 21.9 | 2026-12-28T13:03:02.414312+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 62.772 | 1.4054 | +0.82% | 2.66x |
| 2 | AKE/USD | 56.176 | 0.00038224 | -0.61% | 0.65x |
| 3 | VVV/USD | 51.548 | 32.436 | -0.64% | 3.05x |
| 4 | ALGO/USD | 45.742 | 0.10352 | -0.47% | 7.32x |
| 5 | GWEI/USD | 34.930 | 0.016866 | +0.23% | 0.34x |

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

- Persisted scans: 5671; predictions: 54449; observations: 3424590.
- Matured sampled outcomes across 1/6/24/48h: 166132; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52299239991 · **Generation:** 5671 · **Legacy run:** 52299239991
**Main quote time:** 2026-12-28T13:03:06.355844+00:00 · **Legacy report time:** 2026-12-28T13:03:34.896647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4054 | 81.85 | +0.82% | 2.66x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 32.436 | 63.34 | -0.64% | 3.05x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.10352 | 58.39 | -0.47% | 7.32x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 4 | AKE/USD | 0.00038224 | 49.67 | -0.61% | 0.65x | WEAK 15/100 | EXTREME 100/100 | Do nothing |
| 5 | GWEI/USD | 0.016866 | 29.43 | +0.23% | 0.34x | WEAK 35/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4054 | 80.62 | +0.82% | 2.66x | 3109 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

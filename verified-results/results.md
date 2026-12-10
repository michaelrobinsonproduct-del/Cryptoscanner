# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T08:34:42.393740+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48505095628
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 815e1cefa7bc75ffeebadbf07fcfb3aebd0a5331 (atomic ledger/results publication)
**Ledger generation:** 3653 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.116819 | 66.507 | 65.581 | +2.56% | +0.21% | 0.99x | 5.1 | 2026-12-10T08:34:33.781540+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5497 | 64.547 | 61.537 | +2.08% | +0.55% | 1.03x | 3.6 | 2026-12-10T08:34:33.781540+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TAO/USD | 152.1046 | 61.824 | 60.880 | +1.32% | +0.10% | 1.04x | 6.7 | 2026-12-10T08:34:33.781540+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | FET/USD | 0.0898 | 59.607 | 62.698 | +3.34% | +0.00% | 0.69x | 11.1 | 2026-12-10T08:34:33.781540+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 36.03 | 52.672 | 53.367 | +0.36% | +0.45% | 0.71x | 8.3 | 2026-12-10T08:34:33.781540+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 65.581 | 0.116819 | +0.21% | 0.99x |
| 2 | FET/USD | 62.698 | 0.0898 | +0.00% | 0.69x |
| 3 | DOT/USD | 61.537 | 0.5497 | +0.55% | 1.03x |
| 4 | TAO/USD | 60.880 | 152.1046 | +0.10% | 1.04x |
| 5 | LTC/USD | 53.367 | 36.03 | +0.45% | 0.71x |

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

- Persisted scans: 3653; predictions: 34369; observations: 2213060.
- Matured sampled outcomes across 1/6/24/48h: 96742; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 19; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48505095628 · **Generation:** 3653 · **Legacy run:** 48505095628
**Main quote time:** 2026-12-10T08:34:42.393740+00:00 · **Legacy report time:** 2026-12-10T08:35:28.732419+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.116819 | 66.51 | +0.21% | 0.99x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5497 | 64.55 | +0.55% | 1.03x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD | 152.1046 | 61.82 | +0.10% | 1.04x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | FET/USD | 0.0898 | 59.61 | +0.00% | 0.69x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD ⭐ | 36.03 | 52.67 | +0.45% | 0.71x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5501 | 72.55 | +0.47% | 1.16x | 11011 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 35.99 | 46.47 | +0.33% | 1.39x | 13791 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DOT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

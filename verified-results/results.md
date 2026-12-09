# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T05:54:07.711991+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48238955821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5fe4dc77c6aa81f8a2837d5a98bd6286e0bed125 (atomic ledger/results publication)
**Ledger generation:** 3505 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.113 | 70.109 | 58.458 | +4.53% | +0.18% | 2.08x | 8.8 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 2 | APE/USD | 0.04345 | 63.492 | 69.932 | +7.90% | -0.30% | 0.51x | 16.1 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | XLM/USD | 0.121789 | 61.616 | 47.729 | +0.43% | -0.22% | 3.26x | 1.2 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.0818 | 57.459 | 46.264 | +3.26% | +0.85% | 1.69x | 24.7 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | XBT/USD | 47489.9 | 55.591 | 57.892 | +0.41% | -0.06% | 0.80x | 0.0 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | W/USD | 0.007142 | 30.606 | 34.913 | +1.39% | +0.08% | 0.53x | 11.2 | 2026-12-09T05:54:01.872483+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 69.932 | 0.04345 | -0.30% | 0.51x |
| 2 | PONS/USD | 58.458 | 0.113 | +0.18% | 2.08x |
| 3 | XBT/USD | 57.892 | 47489.9 | -0.06% | 0.80x |
| 4 | XLM/USD | 47.729 | 0.121789 | -0.22% | 3.26x |
| 5 | USELESS/USD | 46.264 | 0.0818 | +0.85% | 1.69x |
| 6 | W/USD | 34.913 | 0.007142 | +0.08% | 0.53x |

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

- Persisted scans: 3505; predictions: 32836; observations: 2124667.
- Matured sampled outcomes across 1/6/24/48h: 92833; gap abstentions: 35521. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48238955821 · **Generation:** 3505 · **Legacy run:** 48238955821
**Main quote time:** 2026-12-09T05:54:07.711991+00:00 · **Legacy report time:** 2026-12-09T05:54:35.440648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.113 | 70.11 | +0.18% | 2.08x | STRONG 90/100 | HIGH 67/100 | Watch |
| 2 | APE/USD | 0.04345 | 63.49 | -0.30% | 0.51x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 3 | XLM/USD | 0.121789 | 61.62 | -0.22% | 3.26x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.0818 | 57.46 | +0.85% | 1.69x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 5 | XBT/USD | 47489.9 | 55.59 | -0.06% | 0.80x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | W/USD | 0.007142 | 30.61 | +0.08% | 0.53x | WEAK 30/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.113 | 70.15 | +0.18% | 2.08x | 1995 | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.0818 | 67.89 | +0.85% | 1.69x | 2399 | STRONG 84/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** PONS/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

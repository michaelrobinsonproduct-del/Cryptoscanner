# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:35:13.339968+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49808071801
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 414e7feba78fd2f8bd043efee720829fcb331ee1 (atomic ledger/results publication)
**Ledger generation:** 4386 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.1971 | 94.661 | 78.533 | +4.01% | +0.23% | 2.68x | 9.0 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.836 | 77.686 | 72.836 | +3.55% | -0.02% | 1.49x | 7.6 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 40.91 | 74.443 | 57.726 | +0.74% | +0.34% | 8.02x | 4.9 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 62.21 | 65.168 | 55.424 | +0.29% | -0.72% | 2.33x | 3.2 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.806 | 64.187 | 72.963 | +6.33% | -1.10% | 0.67x | 12.4 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | WEAK 32/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | LINK/USD | 6.9512 | 61.802 | 46.686 | +0.41% | +0.20% | 2.41x | 3.8 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.597e-06 | 61.492 | 70.647 | +4.05% | -0.36% | 0.26x | 2.8 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 55.02 | 61.311 | 56.645 | +0.36% | +0.02% | 1.46x | 1.8 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.07583 | 54.758 | 62.954 | +4.05% | +0.08% | 0.14x | 9.2 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BASED/USD | 0.05168 | 53.292 | 60.257 | +4.55% | -0.17% | 0.39x | 15.5 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0997 | 50.931 | 63.264 | +3.42% | -0.70% | 0.12x | 10.0 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.609 | 50.773 | 54.755 | +2.17% | +0.25% | 0.48x | 1.8 | 2026-12-16T13:35:07.534160+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 78.533 | 150.1971 | +0.23% | 2.68x |
| 2 | TRUMP/USD | 72.963 | 0.806 | -1.10% | 0.67x |
| 3 | VVV/USD | 72.836 | 23.836 | -0.02% | 1.49x |
| 4 | PEPE/USD | 70.647 | 3.597e-06 | -0.36% | 0.26x |
| 5 | ENA/USD | 63.264 | 0.0997 | -0.70% | 0.12x |
| 6 | CC/USD | 62.954 | 0.07583 | +0.08% | 0.14x |
| 7 | BASED/USD | 60.257 | 0.05168 | -0.17% | 0.39x |
| 8 | LTC/USD | 57.726 | 40.91 | +0.34% | 8.02x |
| 9 | SOL/USD | 56.645 | 55.02 | +0.02% | 1.46x |
| 10 | HYPE/USD | 55.424 | 62.21 | -0.72% | 2.33x |
| 11 | AVAX/USD | 54.755 | 5.609 | +0.25% | 0.48x |
| 12 | LINK/USD | 46.686 | 6.9512 | +0.20% | 2.41x |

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

- Persisted scans: 4386; predictions: 42526; observations: 2651639.
- Matured sampled outcomes across 1/6/24/48h: 124985; gap abstentions: 39848. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49808071801 · **Generation:** 4386 · **Legacy run:** 49808071801
**Main quote time:** 2026-12-16T13:35:13.339968+00:00 · **Legacy report time:** 2026-12-16T13:35:49.458425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.1971 | 94.66 | +0.23% | 2.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 23.836 | 77.69 | -0.02% | 1.49x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 40.91 | 74.44 | +0.34% | 8.02x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 62.21 | 65.17 | -0.72% | 2.33x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD | 0.806 | 64.19 | -1.10% | 0.67x | WEAK 32/100 | EXTREME 91/100 | Do nothing |
| 6 | LINK/USD | 6.9512 | 61.80 | +0.20% | 2.41x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | PEPE/USD | 3.597e-06 | 61.49 | -0.36% | 0.26x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 55.02 | 61.31 | +0.02% | 1.46x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.07583 | 54.76 | +0.08% | 0.14x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | BASED/USD | 0.05168 | 53.29 | -0.17% | 0.39x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 11 | ENA/USD | 0.0997 | 50.93 | -0.70% | 0.12x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | AVAX/USD | 5.609 | 50.77 | +0.25% | 0.48x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.2 | 96.41 | +0.23% | 2.68x | 7423 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

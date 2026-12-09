# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T13:09:07.649060+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48308310596
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b8ab821409c818efeeadc0fd5f79846e454da13 (atomic ledger/results publication)
**Ledger generation:** 3547 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.95 | 111.403 | 97.040 | +6.12% | -0.13% | 2.64x | 1.6 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 49826 | 108.618 | 91.466 | +5.35% | +0.43% | 2.69x | 2.0 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 62 | 95.115 | 81.405 | +3.89% | -0.26% | 12.61x | 1.6 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1480.08 | 93.010 | 77.294 | +3.62% | +0.14% | 3.26x | 6.1 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81253 | 90.378 | 74.724 | +3.05% | +0.13% | 3.54x | 3.2 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.130528 | 84.184 | 68.669 | +2.36% | +0.10% | 19.31x | 5.4 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XMR/USD | 353.59 | 82.802 | 68.282 | +1.95% | -0.10% | 3.79x | 0.3 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 36 | 78.623 | 74.847 | +3.03% | +0.42% | 1.17x | 2.8 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.08039 | 74.372 | 69.330 | +7.22% | -0.10% | 1.55x | 14.9 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.0746 | 73.774 | 77.384 | +6.04% | +0.53% | 0.37x | 24.2 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | AAVE/USD | 90.65 | 71.621 | 56.289 | +2.42% | +0.07% | 2.83x | 3.3 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LINK/USD | 7.47698 | 70.468 | 71.786 | +2.90% | +0.03% | 0.85x | 7.1 | 2026-12-09T13:08:59.177425+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 97.040 | 62.95 | -0.13% | 2.64x |
| 2 | XBT/USD | 91.466 | 49826 | +0.43% | 2.69x |
| 3 | SOL/USD | 81.405 | 62 | -0.26% | 12.61x |
| 4 | TRUST/USD | 77.384 | 0.0746 | +0.53% | 0.37x |
| 5 | ETH/USD | 77.294 | 1480.08 | +0.14% | 3.26x |
| 6 | LTC/USD | 74.847 | 36 | +0.42% | 1.17x |
| 7 | XRP/USD | 74.724 | 0.81253 | +0.13% | 3.54x |
| 8 | LINK/USD | 71.786 | 7.47698 | +0.03% | 0.85x |
| 9 | SYRUP/USD | 69.330 | 0.08039 | -0.10% | 1.55x |
| 10 | ADA/USD | 68.669 | 0.130528 | +0.10% | 19.31x |
| 11 | XMR/USD | 68.282 | 353.59 | -0.10% | 3.79x |
| 12 | AAVE/USD | 56.289 | 90.65 | +0.07% | 2.83x |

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

- Persisted scans: 3547; predictions: 33292; observations: 2149696.
- Matured sampled outcomes across 1/6/24/48h: 93619; gap abstentions: 36037. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48308310596 · **Generation:** 3547 · **Legacy run:** 48308310596
**Main quote time:** 2026-12-09T13:09:07.649060+00:00 · **Legacy report time:** 2026-12-09T13:09:40.574894+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.95 | 111.40 | -0.13% | 2.64x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 49826 | 108.62 | +0.43% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 62 | 95.11 | -0.26% | 12.61x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1480.08 | 93.01 | +0.14% | 3.26x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.81253 | 90.38 | +0.13% | 3.54x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.130528 | 84.18 | +0.10% | 19.31x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | XMR/USD | 353.59 | 82.80 | -0.10% | 3.79x | STRONG 71/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD ⭐ | 36 | 78.62 | +0.42% | 1.17x | STRONG 84/100 | HIGH 62/100 | Watch |
| 9 | SYRUP/USD | 0.08039 | 74.37 | -0.10% | 1.55x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 10 | TRUST/USD | 0.0746 | 73.77 | +0.53% | 0.37x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 11 | AAVE/USD | 90.65 | 71.62 | +0.07% | 2.83x | STRONG 81/100 | HIGH 55/100 | Watch |
| 12 | LINK/USD | 7.47698 | 70.47 | +0.03% | 0.85x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49814.1 | 100.00 | +0.43% | 2.69x | 142927 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1478.9 | 96.24 | +0.14% | 3.26x | 47865 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.81304 | 93.79 | +0.13% | 3.54x | 28354 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ONDO/USD | 0.23564 | 83.98 | +0.66% | 8.46x | 4410 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 36.02 | 76.02 | +0.42% | 1.17x | 13772 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

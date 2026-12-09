# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T21:44:36.716718+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48411609162
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2b1ed592329fa97da66fc53e32403099052d97a (atomic ledger/results publication)
**Ledger generation:** 3593 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.89 | 114.117 | 96.332 | +6.02% | +0.56% | 2.85x | 1.6 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1505.91 | 98.465 | 91.965 | +5.43% | +0.15% | 1.57x | 2.1 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZRO/USD | 0.681 | 96.911 | 79.702 | +6.74% | +0.44% | 58.59x | 14.7 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 50093.5 | 91.789 | 95.340 | +5.92% | +0.06% | 0.62x | 2.2 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 62.01 | 80.377 | 80.717 | +3.90% | +0.42% | 0.76x | 3.2 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.07832 | 76.373 | 80.715 | +11.33% | +0.35% | 0.39x | 17.9 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | VVV/USD | 24.182 | 74.770 | 72.088 | +5.15% | +1.15% | 0.69x | 19.4 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AERO/USD | 0.3313 | 72.017 | 69.590 | +6.22% | +0.12% | 1.18x | 15.1 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XRP/USD | 0.8135 | 71.624 | 76.263 | +3.17% | +0.33% | 0.37x | 1.8 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AUD/USD | 0.6599 | 69.468 | 54.346 | +0.38% | +0.02% | 7.52x | 1.5 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LINK/USD | 7.45772 | 68.609 | 69.775 | +2.64% | +0.34% | 0.71x | 7.4 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PAXG/USD | 3816.17 | 62.191 | 68.752 | +2.33% | +0.08% | 0.30x | 2.8 | 2026-12-09T21:44:27.859022+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 96.332 | 62.89 | +0.56% | 2.85x |
| 2 | XBT/USD | 95.340 | 50093.5 | +0.06% | 0.62x |
| 3 | ETH/USD | 91.965 | 1505.91 | +0.15% | 1.57x |
| 4 | SOL/USD | 80.717 | 62.01 | +0.42% | 0.76x |
| 5 | TRUST/USD | 80.715 | 0.07832 | +0.35% | 0.39x |
| 6 | ZRO/USD | 79.702 | 0.681 | +0.44% | 58.59x |
| 7 | XRP/USD | 76.263 | 0.8135 | +0.33% | 0.37x |
| 8 | VVV/USD | 72.088 | 24.182 | +1.15% | 0.69x |
| 9 | LINK/USD | 69.775 | 7.45772 | +0.34% | 0.71x |
| 10 | AERO/USD | 69.590 | 0.3313 | +0.12% | 1.18x |
| 11 | PAXG/USD | 68.752 | 3816.17 | +0.08% | 0.30x |
| 12 | AUD/USD | 54.346 | 0.6599 | +0.02% | 7.52x |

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

- Persisted scans: 3593; predictions: 33844; observations: 2177180.
- Matured sampled outcomes across 1/6/24/48h: 94973; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48411609162 · **Generation:** 3593 · **Legacy run:** 48411609162
**Main quote time:** 2026-12-09T21:44:36.716718+00:00 · **Legacy report time:** 2026-12-09T21:45:14.872827+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.89 | 114.12 | +0.56% | 2.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1505.91 | 98.46 | +0.15% | 1.57x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | ZRO/USD | 0.681 | 96.91 | +0.44% | 58.59x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 4 | XBT/USD | 50093.5 | 91.79 | +0.06% | 0.62x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD ⭐ | 62.01 | 80.38 | +0.42% | 0.76x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | TRUST/USD | 0.07832 | 76.37 | +0.35% | 0.39x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 7 | VVV/USD ⭐ | 24.182 | 74.77 | +1.15% | 0.69x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 8 | AERO/USD ⭐ | 0.3313 | 72.02 | +0.12% | 1.18x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 9 | XRP/USD | 0.8135 | 71.62 | +0.33% | 0.37x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | AUD/USD | 0.6599 | 69.47 | +0.02% | 7.52x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD ⭐ | 7.45772 | 68.61 | +0.34% | 0.71x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 12 | PAXG/USD | 3816.17 | 62.19 | +0.08% | 0.30x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 62.11 | 100.00 | +0.29% | 2.45x | 45693 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.23 | 85.13 | +1.21% | 1.51x | 8213 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 7.45331 | 84.63 | +0.25% | 2.54x | 8554 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 35.79 | 84.49 | +0.45% | 4.00x | 13309 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | AERO/USD ⭐ | 0.3313 | 80.97 | +0.27% | 10.65x | 3673 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 6 | AAVE/USD | 91.21 | 80.28 | +0.50% | 2.14x | 7111 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD | 0.07034 | 75.69 | +0.19% | 1.61x | 4405 | STRONG 73/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SOL/USD, VVV/USD, AERO/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

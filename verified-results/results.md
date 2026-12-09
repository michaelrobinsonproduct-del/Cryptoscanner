# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T20:20:40.308148+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48395355757
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3ce839bbf4fa50ba9279817a96244ad2465b517e (atomic ledger/results publication)
**Ledger generation:** 3585 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.4281 | 87.465 | 66.730 | +5.07% | +1.57% | 2.29x | 1.4 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.98 | 78.267 | 85.582 | +4.48% | -0.59% | 0.56x | 1.6 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 49444 | 75.133 | 85.258 | +4.55% | -0.93% | 0.45x | 3.1 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1478.47 | 68.431 | 78.702 | +3.51% | -1.10% | 0.52x | 1.7 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | LINK/USD | 7.33337 | 63.532 | 57.547 | +0.93% | -0.74% | 1.97x | 7.9 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TEL/USD | 0.00204 | 61.145 | 63.732 | +9.80% | -1.07% | 1.27x | 24.7 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 31/100 | EXTREME 89/100 | Do nothing | WATCH |
| 7 | SOL/USD | 61.11 | 60.112 | 70.134 | +2.40% | -0.97% | 0.48x | 3.3 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | VVV/USD | 23.686 | 58.978 | 61.664 | +3.00% | -1.07% | 1.27x | 9.7 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 39/100 | HIGH 65/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79977 | 57.438 | 64.371 | +1.43% | -0.77% | 0.69x | 1.3 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.27111 | 57.066 | 42.262 | +0.76% | -0.04% | 2.58x | 3.0 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.3082 | 55.486 | 42.746 | +2.26% | -0.45% | 7.05x | 9.7 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | AAVE/USD | 90.34 | 52.763 | 59.943 | +2.07% | -0.42% | 0.49x | 5.5 | 2026-12-09T20:20:31.745461+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.582 | 61.98 | -0.59% | 0.56x |
| 2 | XBT/USD | 85.258 | 49444 | -0.93% | 0.45x |
| 3 | ETH/USD | 78.702 | 1478.47 | -1.10% | 0.52x |
| 4 | SOL/USD | 70.134 | 61.11 | -0.97% | 0.48x |
| 5 | PEARL/USD | 66.730 | 1.4281 | +1.57% | 2.29x |
| 6 | XRP/USD | 64.371 | 0.79977 | -0.77% | 0.69x |
| 7 | TEL/USD | 63.732 | 0.00204 | -1.07% | 1.27x |
| 8 | VVV/USD | 61.664 | 23.686 | -1.07% | 1.27x |
| 9 | AAVE/USD | 59.943 | 90.34 | -0.42% | 0.49x |
| 10 | LINK/USD | 57.547 | 7.33337 | -0.74% | 1.97x |
| 11 | ANTS/USD | 42.746 | 0.3082 | -0.45% | 7.05x |
| 12 | TRX/USD | 42.262 | 0.27111 | -0.04% | 2.58x |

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

- Persisted scans: 3585; predictions: 33748; observations: 2172396.
- Matured sampled outcomes across 1/6/24/48h: 94711; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48395355757 · **Generation:** 3585 · **Legacy run:** 48395355757
**Main quote time:** 2026-12-09T20:20:40.308148+00:00 · **Legacy report time:** 2026-12-09T20:21:18.857137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4281 | 87.47 | +1.57% | 2.29x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | HYPE/USD | 61.98 | 78.27 | -0.59% | 0.56x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 49444 | 75.13 | -0.93% | 0.45x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1478.47 | 68.43 | -1.10% | 0.52x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 5 | LINK/USD | 7.33337 | 63.53 | -0.74% | 1.97x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | TEL/USD | 0.00204 | 61.15 | -1.07% | 1.27x | WEAK 31/100 | EXTREME 89/100 | Do nothing |
| 7 | SOL/USD | 61.11 | 60.11 | -0.97% | 0.48x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | VVV/USD | 23.686 | 58.98 | -1.07% | 1.27x | WEAK 39/100 | HIGH 65/100 | Watch |
| 9 | XRP/USD | 0.79977 | 57.44 | -0.77% | 0.69x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.27111 | 57.07 | -0.04% | 2.58x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | ANTS/USD | 0.3082 | 55.49 | -0.45% | 7.05x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | AAVE/USD | 90.34 | 52.76 | -0.42% | 0.49x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4282 | 94.63 | +1.57% | 2.29x | 3046 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | APE/USD | 0.04626 | 75.21 | +0.71% | 1.47x | 5218 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

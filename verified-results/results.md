# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:19:19.520481+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46351989754
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 93ee1302523f433df3111a6ea6bb8cdc0e628f47 (atomic ledger/results publication)
**Ledger generation:** 2396 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1671.16 | 76.664 | 62.002 | +1.00% | -0.04% | 2.49x | 0.1 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9859 | 72.506 | 60.691 | +1.08% | -0.25% | 2.31x | 3.7 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94125 | 71.356 | 57.559 | +0.37% | -0.21% | 2.48x | 0.1 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 137.8 | 63.932 | 46.122 | +1.29% | +0.63% | 2.47x | 3.6 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.543e-06 | 62.679 | 57.527 | +2.07% | -0.06% | 1.54x | 2.8 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 67.04 | 59.962 | 66.579 | +1.76% | -0.42% | 0.55x | 1.5 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 765.19 | 59.386 | 66.165 | +1.97% | -0.19% | 0.42x | 5.2 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.05466 | 57.924 | 63.563 | +5.40% | +0.44% | 0.22x | 11.0 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0576865 | 56.556 | 56.711 | +0.43% | -0.12% | 1.04x | 0.0 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 60263 | 55.015 | 58.599 | +0.52% | -0.10% | 0.69x | 0.0 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6799 | 53.853 | 39.762 | +0.67% | +0.05% | 2.38x | 4.3 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 71.8 | 52.899 | 59.015 | +0.67% | -0.21% | 0.49x | 1.4 | 2026-11-30T04:19:11.324129+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.579 | 67.04 | -0.42% | 0.55x |
| 2 | ZEC/USD | 66.165 | 765.19 | -0.19% | 0.42x |
| 3 | ZAMA/USD | 63.563 | 0.05466 | +0.44% | 0.22x |
| 4 | ETH/USD | 62.002 | 1671.16 | -0.04% | 2.49x |
| 5 | NEAR/USD | 60.691 | 2.9859 | -0.25% | 2.31x |
| 6 | SOL/USD | 59.015 | 71.8 | -0.21% | 0.49x |
| 7 | XBT/USD | 58.599 | 60263 | -0.10% | 0.69x |
| 8 | XRP/USD | 57.559 | 0.94125 | -0.21% | 2.48x |
| 9 | PEPE/USD | 57.527 | 3.543e-06 | -0.06% | 1.54x |
| 10 | XDG/USD | 56.711 | 0.0576865 | -0.12% | 1.04x |
| 11 | QNT/USD | 46.122 | 137.8 | +0.63% | 2.47x |
| 12 | UNI/USD | 39.762 | 4.6799 | +0.05% | 2.38x |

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

- Persisted scans: 2396; predictions: 21101; observations: 1451578.
- Matured sampled outcomes across 1/6/24/48h: 54241; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46351989754 · **Generation:** 2396 · **Legacy run:** 46351989754
**Main quote time:** 2026-11-30T04:19:19.520481+00:00 · **Legacy report time:** 2026-11-30T04:20:10.739017+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1671.16 | 76.66 | -0.04% | 2.49x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.9859 | 72.51 | -0.25% | 2.31x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.94125 | 71.36 | -0.21% | 2.48x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD ⭐ | 137.8 | 63.93 | +0.63% | 2.47x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.543e-06 | 62.68 | -0.06% | 1.54x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 67.04 | 59.96 | -0.42% | 0.55x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 765.19 | 59.39 | -0.19% | 0.42x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZAMA/USD | 0.05466 | 57.92 | +0.44% | 0.22x | MODERATE 54/100 | EXTREME 88/100 | Do nothing |
| 9 | XDG/USD | 0.0576865 | 56.56 | -0.12% | 1.04x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 60263 | 55.02 | -0.10% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | UNI/USD | 4.6799 | 53.85 | +0.05% | 2.38x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 71.8 | 52.90 | -0.21% | 0.49x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 137.75 | 52.99 | +0.62% | 2.34x | 6797 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

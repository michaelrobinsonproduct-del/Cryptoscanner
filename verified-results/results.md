# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:38:08.306413+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50881874104
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 646a6f94c1b1c8598afd8bcc09108e08ed30d629 (atomic ledger/results publication)
**Ledger generation:** 4916 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00864 | 58.364 | 70.121 | +7.73% | -1.14% | 0.40x | 11.6 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.07692 | 50.440 | 36.670 | +1.06% | -0.25% | 2.59x | 6.5 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04611 | 47.203 | 53.476 | +3.43% | +0.24% | 0.25x | 6.5 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | DCR/USD | 7.474 | 46.641 | 31.106 | +0.42% | +0.11% | 9.04x | 6.7 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AUD/USD | 0.64859 | 32.869 | 42.098 | +0.34% | -0.02% | 0.08x | 1.2 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.092536 | 30.352 | 35.911 | +0.87% | -0.08% | 0.48x | 2.2 | 2026-12-21T19:38:04.462956+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.121 | 0.00864 | -1.14% | 0.40x |
| 2 | SKY/USD | 53.476 | 0.04611 | +0.24% | 0.25x |
| 3 | AUD/USD | 42.098 | 0.64859 | -0.02% | 0.08x |
| 4 | CC/USD | 36.670 | 0.07692 | -0.25% | 2.59x |
| 5 | CAP/USD | 35.911 | 0.092536 | -0.08% | 0.48x |
| 6 | DCR/USD | 31.106 | 7.474 | +0.11% | 9.04x |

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

- Persisted scans: 4916; predictions: 48015; observations: 2970384.
- Matured sampled outcomes across 1/6/24/48h: 141358; gap abstentions: 48051. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50881874104 · **Generation:** 4916 · **Legacy run:** 50881874104
**Main quote time:** 2026-12-21T19:38:08.306413+00:00 · **Legacy report time:** 2026-12-21T19:38:42.638707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00864 | 58.36 | -1.14% | 0.40x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 2 | CC/USD | 0.07692 | 50.44 | -0.25% | 2.59x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 3 | SKY/USD | 0.04611 | 47.20 | +0.24% | 0.25x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 4 | DCR/USD ⭐ | 7.474 | 46.64 | +0.11% | 9.04x | STRONG 78/100 | HIGH 67/100 | Watch |
| 5 | AUD/USD | 0.64859 | 32.87 | -0.02% | 0.08x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CAP/USD | 0.092536 | 30.35 | -0.08% | 0.48x | WEAK 20/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD ⭐ | 7.469 | 45.07 | +0.11% | 9.04x | 3236 | STRONG 78/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

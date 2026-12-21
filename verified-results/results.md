# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T20:07:37.028703+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50887410566
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b342caad5283bdca89b371480675d96fdb2991d0 (atomic ledger/results publication)
**Ledger generation:** 4920 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00866 | 67.405 | 58.551 | +7.98% | +0.70% | 1.53x | 34.8 | 2026-12-21T20:07:32.173117+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | AUD/USD | 0.64885 | 57.740 | 42.781 | +0.38% | +0.04% | 2.48x | 1.2 | 2026-12-21T20:07:32.173117+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04543 | 45.926 | 40.643 | +1.91% | -1.94% | 8.78x | 11.0 | 2026-12-21T20:07:32.173117+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.07693 | 35.808 | 38.769 | +1.08% | +0.21% | 0.60x | 2.6 | 2026-12-21T20:07:32.173117+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | DCR/USD | 7.471 | 24.712 | 32.825 | +0.38% | +0.16% | 0.11x | 2.7 | 2026-12-21T20:07:32.173117+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 58.551 | 0.00866 | +0.70% | 1.53x |
| 2 | AUD/USD | 42.781 | 0.64885 | +0.04% | 2.48x |
| 3 | SKY/USD | 40.643 | 0.04543 | -1.94% | 8.78x |
| 4 | CC/USD | 38.769 | 0.07693 | +0.21% | 0.60x |
| 5 | DCR/USD | 32.825 | 7.471 | +0.16% | 0.11x |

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

- Persisted scans: 4920; predictions: 48038; observations: 2972799.
- Matured sampled outcomes across 1/6/24/48h: 141383; gap abstentions: 48086. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50887410566 · **Generation:** 4920 · **Legacy run:** 50887410566
**Main quote time:** 2026-12-21T20:07:37.028703+00:00 · **Legacy report time:** 2026-12-21T20:08:18.661183+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00866 | 67.41 | +0.70% | 1.53x | STRONG 79/100 | VERY_HIGH 79/100 | Watch |
| 2 | AUD/USD | 0.64885 | 57.74 | +0.04% | 2.48x | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | SKY/USD | 0.04543 | 45.93 | -1.94% | 8.78x | MODERATE 48/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | CC/USD | 0.07693 | 35.81 | +0.21% | 0.60x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 5 | DCR/USD | 7.471 | 24.71 | +0.16% | 0.11x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00862 | 74.80 | +0.70% | 1.53x | 3224 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

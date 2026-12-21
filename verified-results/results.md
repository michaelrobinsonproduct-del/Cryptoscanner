# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:22:29.332045+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50867838723
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6ed28c2a7e612a8067978faa2576bb7953e51cd (atomic ledger/results publication)
**Ledger generation:** 4909 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04634 | 61.479 | 56.980 | +3.95% | +0.74% | 1.08x | 6.5 | 2026-12-21T18:22:26.574786+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00856 | 55.678 | 64.141 | +6.73% | -4.69% | 23.15x | 23.4 | 2026-12-21T18:22:26.574786+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | CAP/USD | 0.093587 | 54.123 | 42.284 | +2.01% | +0.12% | 2.12x | 5.6 | 2026-12-21T18:22:26.574786+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ENSO/USD | 0.322 | 44.234 | 47.598 | +3.24% | -0.34% | 0.83x | 12.4 | 2026-12-21T18:22:26.574786+00:00 | Not calibrated | WEAK 22/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.64859 | 36.773 | 39.681 | +0.34% | -0.02% | 0.72x | 1.9 | 2026-12-21T18:22:26.574786+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 64.141 | 0.00856 | -4.69% | 23.15x |
| 2 | SKY/USD | 56.980 | 0.04634 | +0.74% | 1.08x |
| 3 | ENSO/USD | 47.598 | 0.322 | -0.34% | 0.83x |
| 4 | CAP/USD | 42.284 | 0.093587 | +0.12% | 2.12x |
| 5 | AUD/USD | 39.681 | 0.64859 | -0.02% | 0.72x |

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

- Persisted scans: 4909; predictions: 47968; observations: 2966156.
- Matured sampled outcomes across 1/6/24/48h: 141287; gap abstentions: 47920. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50867838723 · **Generation:** 4909 · **Legacy run:** 50867838723
**Main quote time:** 2026-12-21T18:22:29.332045+00:00 · **Legacy report time:** 2026-12-21T18:23:04.744507+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04634 | 61.48 | +0.74% | 1.08x | STRONG 76/100 | HIGH 67/100 | Watch |
| 2 | FUN/USD | 0.00856 | 55.68 | -4.69% | 23.15x | MODERATE 48/100 | EXTREME 89/100 | Do nothing |
| 3 | CAP/USD ⭐ | 0.093587 | 54.12 | +0.12% | 2.12x | STRONG 82/100 | HIGH 67/100 | Watch |
| 4 | ENSO/USD | 0.322 | 44.23 | -0.34% | 0.83x | WEAK 22/100 | EXTREME 86/100 | Do nothing |
| 5 | AUD/USD | 0.64859 | 36.77 | -0.02% | 0.72x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04649 | 74.10 | +0.74% | 1.08x | 3838 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD ⭐ | 0.093587 | 55.95 | +0.12% | 2.12x | 2413 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SKY/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

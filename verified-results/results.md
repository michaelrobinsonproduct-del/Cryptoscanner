# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T04:12:04.418666+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50221889653
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72f58d8a0b293591b0f243e43b4b4cd16771ffbe (atomic ledger/results publication)
**Ledger generation:** 4554 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STX/USD | 0.1844 | 74.628 | 60.710 | +5.73% | -0.22% | 4.63x | 27.1 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.73 | 63.556 | 56.666 | +0.35% | -0.03% | 1.70x | 1.6 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2474 | 62.034 | 58.967 | +0.79% | -0.01% | 1.31x | 3.1 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLD/USD | 0.229 | 59.479 | 63.487 | +3.48% | +0.09% | 0.56x | 8.7 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5633 | 59.318 | 59.873 | +0.95% | -0.09% | 0.99x | 3.6 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7647 | 56.854 | 57.781 | +0.44% | -0.17% | 0.99x | 0.7 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | AUD/USD | 0.64654 | 56.625 | 41.540 | +0.30% | +0.02% | 5.36x | 0.8 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.52407 | 55.769 | 61.074 | +1.00% | -0.09% | 0.52x | 1.9 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.127981 | 51.254 | 60.601 | +0.81% | -0.29% | 0.21x | 0.1 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.0355 | 50.489 | 55.478 | +1.43% | -0.56% | 0.78x | 2.8 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5787 | 49.349 | 49.470 | +1.60% | -0.21% | 1.09x | 3.5 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.045779 | 48.603 | 54.675 | +0.34% | -0.03% | 0.41x | 0.0 | 2026-12-18T04:11:56.377405+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLD/USD | 63.487 | 0.229 | +0.09% | 0.56x |
| 2 | LINK/USD | 61.074 | 7.52407 | -0.09% | 0.52x |
| 3 | STX/USD | 60.710 | 0.1844 | -0.22% | 4.63x |
| 4 | ADA/USD | 60.601 | 0.127981 | -0.29% | 0.21x |
| 5 | SUI/USD | 59.873 | 0.5633 | -0.09% | 0.99x |
| 6 | NEAR/USD | 58.967 | 2.2474 | -0.01% | 1.31x |
| 7 | XRP/USD | 57.781 | 0.7647 | -0.17% | 0.99x |
| 8 | HYPE/USD | 56.666 | 62.73 | -0.03% | 1.70x |
| 9 | NIGHT/USD | 55.478 | 0.0355 | -0.56% | 0.78x |
| 10 | XDG/USD | 54.675 | 0.045779 | -0.03% | 0.41x |
| 11 | DOT/USD | 49.470 | 0.5787 | -0.21% | 1.09x |
| 12 | AUD/USD | 41.540 | 0.64654 | +0.02% | 5.36x |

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

- Persisted scans: 4554; predictions: 44519; observations: 2752345.
- Matured sampled outcomes across 1/6/24/48h: 132767; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50221889653 · **Generation:** 4554 · **Legacy run:** 50221889653
**Main quote time:** 2026-12-18T04:12:04.418666+00:00 · **Legacy report time:** 2026-12-18T04:12:44.110646+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STX/USD | 0.1844 | 74.63 | -0.22% | 4.63x | MODERATE 57/100 | VERY_HIGH 78/100 | Watch |
| 2 | HYPE/USD | 62.73 | 63.56 | -0.03% | 1.70x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.2474 | 62.03 | -0.01% | 1.31x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | WLD/USD | 0.229 | 59.48 | +0.09% | 0.56x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.5633 | 59.32 | -0.09% | 0.99x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.7647 | 56.85 | -0.17% | 0.99x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | AUD/USD | 0.64654 | 56.62 | +0.02% | 5.36x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.52407 | 55.77 | -0.09% | 0.52x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ADA/USD | 0.127981 | 51.25 | -0.29% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NIGHT/USD | 0.0355 | 50.49 | -0.56% | 0.78x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | DOT/USD | 0.5787 | 49.35 | -0.21% | 1.09x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.045779 | 48.60 | -0.03% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T23:56:45.268802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53057842886
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e43f8ffe70df2562c237c272741e1482f3249ea6 (atomic ledger/results publication)
**Ledger generation:** 6098 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10752 | 99.164 | 99.535 | +10.47% | -1.46% | 1.69x | 0.9 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | STRK/USD | 0.07732 | 89.674 | 84.662 | +5.07% | +0.04% | 1.48x | 11.6 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.92 | 88.598 | 93.240 | +5.67% | -0.07% | 0.57x | 2.9 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZEC/USD | 1010.55 | 74.988 | 78.959 | +3.82% | +0.11% | 0.55x | 5.5 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72972 | 56.603 | 56.467 | +1.82% | +0.16% | 0.94x | 1.6 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PAXG/USD | 3554.14 | 46.587 | 50.609 | +1.34% | +0.00% | 0.60x | 0.0 | 2026-12-31T23:56:39.650039+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.535 | 0.10752 | -1.46% | 1.69x |
| 2 | HYPE/USD | 93.240 | 69.92 | -0.07% | 0.57x |
| 3 | STRK/USD | 84.662 | 0.07732 | +0.04% | 1.48x |
| 4 | ZEC/USD | 78.959 | 1010.55 | +0.11% | 0.55x |
| 5 | DGAI/USD | 56.467 | 0.72972 | +0.16% | 0.94x |
| 6 | PAXG/USD | 50.609 | 3554.14 | +0.00% | 0.60x |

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

- Persisted scans: 6098; predictions: 59122; observations: 3682838.
- Matured sampled outcomes across 1/6/24/48h: 182854; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1337 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53057842886 · **Generation:** 6098 · **Legacy run:** 53057842886
**Main quote time:** 2026-12-31T23:56:45.268802+00:00 · **Legacy report time:** 2026-12-31T23:57:35.278577+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10752 | 99.16 | -1.46% | 1.69x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 2 | STRK/USD | 0.07732 | 89.67 | +0.04% | 1.48x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 69.92 | 88.60 | -0.07% | 0.57x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZEC/USD | 1010.55 | 74.99 | +0.11% | 0.55x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | DGAI/USD | 0.72972 | 56.60 | +0.16% | 0.94x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 6 | PAXG/USD | 3554.14 | 46.59 | +0.00% | 0.60x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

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

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T17:46:37.359719+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47680945986
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 18eeed581ce96a0bc3a6a02255c8e9856153f5c0 (atomic ledger/results publication)
**Ledger generation:** 3276 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46328.9 | 100.590 | 99.838 | +7.67% | -0.57% | 1.36x | 0.3 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 5.421 | 100.533 | 94.466 | +11.11% | +0.02% | 1.60x | 11.1 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0057 | 100.407 | 95.025 | +6.97% | -0.02% | 1.55x | 5.5 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1437.05 | 99.273 | 99.374 | +8.22% | -0.33% | 1.15x | 1.3 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487921 | 94.522 | 99.713 | +9.67% | -0.38% | 0.67x | 0.6 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 61.69 | 92.976 | 99.189 | +9.09% | -0.59% | 0.68x | 1.6 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | AAVE/USD | 83.14 | 92.365 | 86.594 | +9.01% | -0.11% | 1.63x | 6.0 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TAO/USD | 155.9009 | 90.551 | 97.321 | +8.17% | -0.31% | 0.48x | 5.4 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.59 | 88.534 | 89.491 | +5.17% | -0.05% | 0.93x | 3.4 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128584 | 81.961 | 87.922 | +5.35% | -0.24% | 0.52x | 9.0 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77308 | 79.471 | 87.830 | +4.88% | -0.34% | 0.33x | 2.7 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 456.9 | 78.780 | 85.911 | +7.57% | -0.21% | 0.39x | 5.0 | 2026-12-06T17:46:29.612258+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.838 | 46328.9 | -0.57% | 1.36x |
| 2 | XDG/USD | 99.713 | 0.0487921 | -0.38% | 0.67x |
| 3 | ETH/USD | 99.374 | 1437.05 | -0.33% | 1.15x |
| 4 | SOL/USD | 99.189 | 61.69 | -0.59% | 0.68x |
| 5 | TAO/USD | 97.321 | 155.9009 | -0.31% | 0.48x |
| 6 | UNI/USD | 95.025 | 4.0057 | -0.02% | 1.55x |
| 7 | INJ/USD | 94.466 | 5.421 | +0.02% | 1.60x |
| 8 | SUI/USD | 89.491 | 0.59 | -0.05% | 0.93x |
| 9 | ADA/USD | 87.922 | 0.128584 | -0.24% | 0.52x |
| 10 | XRP/USD | 87.830 | 0.77308 | -0.34% | 0.33x |
| 11 | AAVE/USD | 86.594 | 83.14 | -0.11% | 1.63x |
| 12 | BNB/USD | 85.911 | 456.9 | -0.21% | 0.39x |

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

- Persisted scans: 3276; predictions: 30273; observations: 1986878.
- Matured sampled outcomes across 1/6/24/48h: 85085; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 567 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47680945986 · **Generation:** 3276 · **Legacy run:** 47680945986
**Main quote time:** 2026-12-06T17:46:37.359719+00:00 · **Legacy report time:** 2026-12-06T17:47:02.037658+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 46328.9 | 100.59 | -0.57% | 1.36x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD | 5.421 | 100.53 | +0.02% | 1.60x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD | 4.0057 | 100.41 | -0.02% | 1.55x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1437.05 | 99.27 | -0.33% | 1.15x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0487921 | 94.52 | -0.38% | 0.67x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 61.69 | 92.98 | -0.59% | 0.68x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | AAVE/USD | 83.14 | 92.36 | -0.11% | 1.63x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | TAO/USD | 155.9009 | 90.55 | -0.31% | 0.48x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.59 | 88.53 | -0.05% | 0.93x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 10 | ADA/USD | 0.128584 | 81.96 | -0.24% | 0.52x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.77308 | 79.47 | -0.34% | 0.33x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 456.9 | 78.78 | -0.21% | 0.39x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |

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

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T15:01:05.163441+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49124321103
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4010929ab12df35d774dbc3e1d9a497205af42b6 (atomic ledger/results publication)
**Ledger generation:** 4015 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.75 | 91.554 | 83.158 | +4.15% | +0.03% | 1.82x | 1.6 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.152 | 85.548 | 68.814 | +8.09% | +0.47% | 2.44x | 18.7 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 3.9553 | 83.152 | 67.482 | +4.46% | +0.44% | 2.35x | 7.3 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47955.9 | 75.607 | 60.183 | +0.74% | +0.08% | 3.03x | 0.0 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1481.81 | 73.678 | 66.637 | +1.67% | -0.06% | 1.74x | 0.1 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 729.77 | 67.174 | 69.923 | +2.21% | -0.03% | 0.74x | 1.1 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.86079 | 66.018 | 68.375 | +4.21% | -0.48% | 1.00x | 11.7 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78466 | 63.584 | 60.654 | +0.96% | -0.04% | 1.31x | 2.2 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.5239 | 62.044 | 67.170 | +2.05% | +0.18% | 0.40x | 4.4 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5541 | 60.143 | 50.802 | +2.97% | -0.13% | 2.00x | 3.6 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SOL/USD | 57.65 | 59.848 | 60.999 | +0.98% | +0.14% | 0.82x | 1.7 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | KAS/USD | 0.02449 | 58.838 | 68.445 | +9.92% | -0.37% | 0.22x | 28.5 | 2026-12-13T15:00:59.231135+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 83.158 | 61.75 | +0.03% | 1.82x |
| 2 | ZEC/USD | 69.923 | 729.77 | -0.03% | 0.74x |
| 3 | LIGHTER/USD | 68.814 | 2.152 | +0.47% | 2.44x |
| 4 | KAS/USD | 68.445 | 0.02449 | -0.37% | 0.22x |
| 5 | DGAI/USD | 68.375 | 0.86079 | -0.48% | 1.00x |
| 6 | UNI/USD | 67.482 | 3.9553 | +0.44% | 2.35x |
| 7 | NEAR/USD | 67.170 | 2.5239 | +0.18% | 0.40x |
| 8 | ETH/USD | 66.637 | 1481.81 | -0.06% | 1.74x |
| 9 | SOL/USD | 60.999 | 57.65 | +0.14% | 0.82x |
| 10 | XRP/USD | 60.654 | 0.78466 | -0.04% | 1.31x |
| 11 | XBT/USD | 60.183 | 47955.9 | +0.08% | 3.03x |
| 12 | DOT/USD | 50.802 | 0.5541 | -0.13% | 2.00x |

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

- Persisted scans: 4015; predictions: 38408; observations: 2429386.
- Matured sampled outcomes across 1/6/24/48h: 112771; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 955 (sampled only; not a success-rate estimate).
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

**Writer:** 49124321103 · **Generation:** 4015 · **Legacy run:** 49124321103
**Main quote time:** 2026-12-13T15:01:05.163441+00:00 · **Legacy report time:** 2026-12-13T15:02:00.803958+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.75 | 91.55 | +0.03% | 1.82x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.152 | 85.55 | +0.47% | 2.44x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.9553 | 83.15 | +0.44% | 2.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47955.9 | 75.61 | +0.08% | 3.03x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1481.81 | 73.68 | -0.06% | 1.74x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 729.77 | 67.17 | -0.03% | 0.74x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | DGAI/USD | 0.86079 | 66.02 | -0.48% | 1.00x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 8 | XRP/USD | 0.78466 | 63.58 | -0.04% | 1.31x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | NEAR/USD | 2.5239 | 62.04 | +0.18% | 0.40x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5541 | 60.14 | -0.13% | 2.00x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 11 | SOL/USD | 57.65 | 59.85 | +0.14% | 0.82x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | KAS/USD | 0.02449 | 58.84 | -0.37% | 0.22x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9642 | 82.69 | +0.44% | 2.35x | 7260 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.152 | 79.05 | +0.47% | 2.44x | 2720 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47978.9 | 69.70 | +0.08% | 3.03x | 107956 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LIGHTER/USD, UNI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T19:32:16.871515+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53187475440
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ccb5880d971f36a2a9a729aaa988002e4bdfdb4 (atomic ledger/results publication)
**Ledger generation:** 6179 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.547 | 117.166 | 95.458 | +10.96% | +1.34% | 3.08x | 9.1 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6779 | 113.135 | 97.385 | +7.23% | +0.15% | 3.24x | 5.2 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.006521 | 88.028 | 73.258 | +9.03% | -0.05% | 7.43x | 6.1 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | ADA/USD | 0.127437 | 85.344 | 69.302 | +2.28% | +0.21% | 7.61x | 3.3 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | USELESS/USD | 0.10578 | 81.149 | 79.246 | +8.93% | +0.51% | 0.93x | 10.4 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 72.9 | 79.288 | 83.522 | +4.17% | +0.39% | 0.38x | 1.4 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75081 | 78.359 | 66.208 | +1.63% | +0.12% | 2.16x | 0.4 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1611.57 | 72.846 | 61.139 | +0.88% | +0.08% | 2.13x | 0.1 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.76649 | 71.842 | 73.419 | +5.08% | +0.05% | 0.82x | 13.8 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1316 | 70.537 | 79.302 | +7.69% | +0.00% | 0.12x | 15.2 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.003801 | 66.343 | 67.785 | +3.51% | +0.93% | 0.39x | 5.3 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5329 | 65.980 | 50.135 | +2.19% | +0.17% | 2.86x | 1.9 | 2027-01-01T19:32:10.798172+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.385 | 2.6779 | +0.15% | 3.24x |
| 2 | VVV/USD | 95.458 | 38.547 | +1.34% | 3.08x |
| 3 | HYPE/USD | 83.522 | 72.9 | +0.39% | 0.38x |
| 4 | ENA/USD | 79.302 | 0.1316 | +0.00% | 0.12x |
| 5 | USELESS/USD | 79.246 | 0.10578 | +0.51% | 0.93x |
| 6 | DGAI/USD | 73.419 | 0.76649 | +0.05% | 0.82x |
| 7 | DRIFT/USD | 73.258 | 0.006521 | -0.05% | 7.43x |
| 8 | ADA/USD | 69.302 | 0.127437 | +0.21% | 7.61x |
| 9 | PUMP/USD | 67.785 | 0.003801 | +0.93% | 0.39x |
| 10 | XRP/USD | 66.208 | 0.75081 | +0.12% | 2.16x |
| 11 | ETH/USD | 61.139 | 1611.57 | +0.08% | 2.13x |
| 12 | DOT/USD | 50.135 | 0.5329 | +0.17% | 2.86x |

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

- Persisted scans: 6179; predictions: 60039; observations: 3731914.
- Matured sampled outcomes across 1/6/24/48h: 186850; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53187475440 · **Generation:** 6179 · **Legacy run:** 53187475440
**Main quote time:** 2027-01-01T19:32:16.871515+00:00 · **Legacy report time:** 2027-01-01T19:32:53.720379+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.547 | 117.17 | +1.34% | 3.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6779 | 113.14 | +0.15% | 3.24x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | DRIFT/USD | 0.006521 | 88.03 | -0.05% | 7.43x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 4 | ADA/USD | 0.127437 | 85.34 | +0.21% | 7.61x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | USELESS/USD | 0.10578 | 81.15 | +0.51% | 0.93x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 72.9 | 79.29 | +0.39% | 0.38x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD ⭐ | 0.75081 | 78.36 | +0.12% | 2.16x | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1611.57 | 72.85 | +0.08% | 2.13x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | DGAI/USD | 0.76649 | 71.84 | +0.05% | 0.82x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | ENA/USD | 0.1316 | 70.54 | +0.00% | 0.12x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | PUMP/USD | 0.003801 | 66.34 | +0.93% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5329 | 65.98 | +0.17% | 2.86x | STRONG 78/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.512 | 97.02 | +1.34% | 3.08x | 11645 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6762 | 95.75 | +0.15% | 3.24x | 20597 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.14108 | 79.37 | +0.26% | 2.52x | 5089 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.75093 | 76.46 | +0.12% | 2.16x | 19394 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T10:21:31.594311+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53283241963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f79f6407c6b11248bb4e668b3e44367294912a88 (atomic ledger/results publication)
**Ledger generation:** 6239 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0738 | 68.411 | 58.597 | +1.10% | +1.23% | 1.37x | 8.1 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.08954 | 48.105 | 34.644 | +1.18% | -0.31% | 3.22x | 17.9 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003574 | 47.397 | 54.504 | +1.39% | +0.28% | 0.15x | 11.2 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04103 | 45.149 | 40.027 | +0.66% | -0.12% | 1.57x | 2.4 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.75419 | 43.623 | 44.330 | +0.51% | -0.24% | 1.05x | 7.7 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | WLD/USD | 0.2164 | 25.701 | 31.816 | +0.60% | +0.05% | 0.37x | 18.5 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00885 | 19.386 | 27.692 | +0.45% | -0.11% | 0.23x | 22.6 | 2027-01-02T10:21:27.742884+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 58.597 | 0.0738 | +1.23% | 1.37x |
| 2 | PUMP/USD | 54.504 | 0.003574 | +0.28% | 0.15x |
| 3 | DGAI/USD | 44.330 | 0.75419 | -0.24% | 1.05x |
| 4 | NIGHT/USD | 40.027 | 0.04103 | -0.12% | 1.57x |
| 5 | CAP/USD | 34.644 | 0.08954 | -0.31% | 3.22x |
| 6 | WLD/USD | 31.816 | 0.2164 | +0.05% | 0.37x |
| 7 | MON/USD | 27.692 | 0.00885 | -0.11% | 0.23x |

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

- Persisted scans: 6239; predictions: 60425; observations: 3768273.
- Matured sampled outcomes across 1/6/24/48h: 189288; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53283241963 · **Generation:** 6239 · **Legacy run:** 53283241963
**Main quote time:** 2027-01-02T10:21:31.594311+00:00 · **Legacy report time:** 2027-01-02T10:22:06.335257+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0738 | 68.41 | +1.23% | 1.37x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD | 0.08954 | 48.10 | -0.31% | 3.22x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 3 | PUMP/USD | 0.003574 | 47.40 | +0.28% | 0.15x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04103 | 45.15 | -0.12% | 1.57x | WEAK 43/100 | HIGH 66/100 | Watch |
| 5 | DGAI/USD | 0.75419 | 43.62 | -0.24% | 1.05x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | WLD/USD | 0.2164 | 25.70 | +0.05% | 0.37x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | MON/USD | 0.00885 | 19.39 | -0.11% | 0.23x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07363 | 52.51 | +1.23% | 1.37x | 10583 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

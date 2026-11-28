# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:13:04.761288+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46190124217
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2232bad0b0e5776c834fc3a8e15e457dd8192e8a (atomic ledger/results publication)
**Ledger generation:** 2207 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05219 | 73.324 | 79.373 | +3.88% | -0.17% | 0.48x | 1.9 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XMR/USD | 417.93 | 72.152 | 70.446 | +2.62% | +0.91% | 0.72x | 5.8 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | BCH/USD | 210.61 | 61.928 | 44.596 | +1.74% | +0.47% | 7.76x | 6.2 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024698 | 61.800 | 59.183 | +4.15% | +1.09% | 0.72x | 2.4 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | VVV/USD | 26.299 | 45.515 | 52.268 | +2.14% | -0.14% | 0.39x | 7.6 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00111541 | 36.423 | 40.589 | +2.66% | +0.82% | 0.17x | 24.4 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07474 | 30.762 | 37.709 | +0.80% | +0.20% | 0.20x | 5.4 | 2026-11-28T21:13:01.331607+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.373 | 0.05219 | -0.17% | 0.48x |
| 2 | XMR/USD | 70.446 | 417.93 | +0.91% | 0.72x |
| 3 | SENT/USD | 59.183 | 0.024698 | +1.09% | 0.72x |
| 4 | VVV/USD | 52.268 | 26.299 | -0.14% | 0.39x |
| 5 | BCH/USD | 44.596 | 210.61 | +0.47% | 7.76x |
| 6 | AKE/USD | 40.589 | 0.00111541 | +0.82% | 0.17x |
| 7 | CC/USD | 37.709 | 0.07474 | +0.20% | 0.20x |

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

- Persisted scans: 2207; predictions: 19481; observations: 1336524.
- Matured sampled outcomes across 1/6/24/48h: 47695; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46190124217 · **Generation:** 2207 · **Legacy run:** 46190124217
**Main quote time:** 2026-11-28T21:13:04.761288+00:00 · **Legacy report time:** 2026-11-28T21:14:03.428098+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05219 | 73.32 | -0.17% | 0.48x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | XMR/USD | 417.93 | 72.15 | +0.91% | 0.72x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | BCH/USD ⭐ | 210.61 | 61.93 | +0.47% | 7.76x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 4 | SENT/USD | 0.024698 | 61.80 | +1.09% | 0.72x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 5 | VVV/USD | 26.299 | 45.51 | -0.14% | 0.39x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | AKE/USD | 0.00111541 | 36.42 | +0.82% | 0.17x | WEAK 38/100 | EXTREME 87/100 | Do nothing |
| 7 | CC/USD | 0.07474 | 30.76 | +0.20% | 0.20x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 209.48 | 51.15 | +0.47% | 7.76x | 2351 | STRONG 91/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

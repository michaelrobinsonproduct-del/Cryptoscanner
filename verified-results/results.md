# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T00:45:08.473729+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47455960789
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 203fd8c7bf91866c3c2736c155e9c7c3ef633910 (atomic ledger/results publication)
**Ledger generation:** 3061 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BIGTIME/USD | 0.004787 | 111.284 | 76.132 | +8.03% | +4.03% | 3.23x | 2.1 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.03425 | 79.871 | 94.171 | +6.73% | -2.48% | 0.81x | 11.7 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | SKY/USD | 0.04143 | 51.519 | 52.880 | +3.58% | -0.10% | 0.91x | 12.1 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | PAXG/USD | 3760.1 | 48.472 | 56.496 | +0.29% | +0.11% | 0.14x | 1.0 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZRO/USD | 0.723 | 36.215 | 50.608 | +2.99% | -1.90% | 0.51x | 27.7 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 13/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | SKR/USD | 0.007572 | 30.183 | 30.974 | +1.60% | +0.25% | 0.80x | 22.5 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | KAS/USD | 0.02216 | 24.768 | 25.186 | +0.54% | +0.64% | 0.64x | 40.7 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 27/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | BILL/USD | 0.00319 | 18.646 | 24.023 | +0.31% | -0.13% | 0.53x | 21.9 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | CT/USD | 0.1246 | 18.306 | 21.946 | +0.40% | +0.00% | 0.64x | 24.1 | 2026-12-05T00:45:05.520090+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 94.171 | 0.03425 | -2.48% | 0.81x |
| 2 | BIGTIME/USD | 76.132 | 0.004787 | +4.03% | 3.23x |
| 3 | PAXG/USD | 56.496 | 3760.1 | +0.11% | 0.14x |
| 4 | SKY/USD | 52.880 | 0.04143 | -0.10% | 0.91x |
| 5 | ZRO/USD | 50.608 | 0.723 | -1.90% | 0.51x |
| 6 | SKR/USD | 30.974 | 0.007572 | +0.25% | 0.80x |
| 7 | KAS/USD | 25.186 | 0.02216 | +0.64% | 0.64x |
| 8 | BILL/USD | 24.023 | 0.00319 | -0.13% | 0.53x |
| 9 | CT/USD | 21.946 | 0.1246 | +0.00% | 0.64x |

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

- Persisted scans: 3061; predictions: 27782; observations: 1856445.
- Matured sampled outcomes across 1/6/24/48h: 76923; gap abstentions: 30690. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47455960789 · **Generation:** 3061 · **Legacy run:** 47455960789
**Main quote time:** 2026-12-05T00:45:08.473729+00:00 · **Legacy report time:** 2026-12-05T00:45:34.429058+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BIGTIME/USD | 0.004787 | 111.28 | +4.03% | 3.23x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.03425 | 79.87 | -2.48% | 0.81x | WEAK 40/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | SKY/USD | 0.04143 | 51.52 | -0.10% | 0.91x | WEAK 26/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | PAXG/USD | 3760.1 | 48.47 | +0.11% | 0.14x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZRO/USD | 0.723 | 36.22 | -1.90% | 0.51x | WEAK 13/100 | EXTREME 92/100 | Do nothing |
| 6 | SKR/USD | 0.007572 | 30.18 | +0.25% | 0.80x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 7 | KAS/USD | 0.02216 | 24.77 | +0.64% | 0.64x | WEAK 27/100 | EXTREME 92/100 | Do nothing |
| 8 | BILL/USD | 0.00319 | 18.65 | -0.13% | 0.53x | WEAK 4/100 | EXTREME 93/100 | Do nothing |
| 9 | CT/USD | 0.1246 | 18.31 | +0.00% | 0.64x | WEAK 19/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETHFI/USD | 0.3665 | 35.90 | +1.52% | 1.50x | 1174 | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 2 | LUNA/USD | 3.864e-05 | 35.36 | +1.13% | 1.11x | 2686 | WEAK 38/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

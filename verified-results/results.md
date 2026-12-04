# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T23:45:13.914399+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47448493426
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cbff1166596e88ba357192e089e4a9e14bd620a9 (atomic ledger/results publication)
**Ledger generation:** 3056 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10222 | 109.703 | 87.766 | +8.78% | +4.72% | 0.83x | 24.5 | 2026-12-04T23:45:11.379798+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 2 | XAUT/USD | 3751.2 | 69.991 | 53.561 | +1.19% | +0.29% | 2.62x | 0.3 | 2026-12-04T23:45:11.379798+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PAXG/USD | 3751.36 | 59.654 | 62.172 | +1.15% | +0.22% | 0.64x | 1.8 | 2026-12-04T23:45:11.379798+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02407 | 42.428 | 40.489 | +0.29% | +0.17% | 1.11x | 4.2 | 2026-12-04T23:45:11.379798+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADI/USD | 7.0186 | 10.061 | 20.095 | +0.35% | -0.22% | 0.10x | 26.9 | 2026-12-04T23:45:11.379798+00:00 | Not calibrated | WEAK 0/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 87.766 | 0.10222 | +4.72% | 0.83x |
| 2 | PAXG/USD | 62.172 | 3751.36 | +0.22% | 0.64x |
| 3 | XAUT/USD | 53.561 | 3751.2 | +0.29% | 2.62x |
| 4 | XDC/USD | 40.489 | 0.02407 | +0.17% | 1.11x |
| 5 | ADI/USD | 20.095 | 7.0186 | -0.22% | 0.10x |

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

- Persisted scans: 3056; predictions: 27744; observations: 1853425.
- Matured sampled outcomes across 1/6/24/48h: 76779; gap abstentions: 30629. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47448493426 · **Generation:** 3056 · **Legacy run:** 47448493426
**Main quote time:** 2026-12-04T23:45:13.914399+00:00 · **Legacy report time:** 2026-12-04T23:45:39.319326+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10222 | 109.70 | +4.72% | 0.83x | STRONG 70/100 | VERY_HIGH 84/100 | Watch |
| 2 | XAUT/USD ⭐ | 3751.2 | 69.99 | +0.29% | 2.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD | 3751.36 | 59.65 | +0.22% | 0.64x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDC/USD | 0.02407 | 42.43 | +0.17% | 1.11x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 5 | ADI/USD | 7.0186 | 10.06 | -0.22% | 0.10x | WEAK 0/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3746.5 | 65.75 | +0.29% | 2.62x | 6050 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

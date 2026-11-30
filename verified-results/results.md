# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T09:59:13.709583+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46394969185
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 553ad539296efb23d952cd597578c97dd38860be (atomic ledger/results publication)
**Ledger generation:** 2429 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07667 | 78.155 | 62.241 | +6.10% | +0.18% | 3.81x | 30.2 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9836 | 74.572 | 60.315 | +1.00% | +0.02% | 2.42x | 3.4 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0576843 | 71.980 | 55.797 | +0.43% | +0.24% | 11.00x | 1.0 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 66.2 | 70.690 | 57.645 | +0.49% | -0.39% | 2.58x | 1.5 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | RE/USD | 0.22064 | 58.993 | 54.458 | +11.18% | +1.61% | 0.65x | 43.5 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 44/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.509e-06 | 54.627 | 49.540 | +1.09% | +0.03% | 1.49x | 2.8 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PONS/USD | 0.12 | 49.860 | 30.231 | +0.33% | +0.93% | 16.72x | 8.3 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04843 | 45.974 | 54.006 | +3.37% | -0.84% | 0.62x | 6.2 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.6357 | 43.191 | 36.520 | +0.79% | -0.33% | 1.83x | 3.1 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ZEREBRO/USD | 0.02124 | 40.737 | 43.190 | +3.11% | -0.23% | 0.87x | 18.9 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | SHIB/USD | 3.619e-06 | 32.679 | 35.040 | +0.84% | -0.14% | 0.83x | 8.3 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | W/USD | 0.00891 | 21.190 | 29.709 | +0.56% | -0.56% | 0.43x | 11.2 | 2026-11-30T09:59:06.187545+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 62.241 | 0.07667 | +0.18% | 3.81x |
| 2 | NEAR/USD | 60.315 | 2.9836 | +0.02% | 2.42x |
| 3 | HYPE/USD | 57.645 | 66.2 | -0.39% | 2.58x |
| 4 | XDG/USD | 55.797 | 0.0576843 | +0.24% | 11.00x |
| 5 | RE/USD | 54.458 | 0.22064 | +1.61% | 0.65x |
| 6 | SKY/USD | 54.006 | 0.04843 | -0.84% | 0.62x |
| 7 | PEPE/USD | 49.540 | 3.509e-06 | +0.03% | 1.49x |
| 8 | ZEREBRO/USD | 43.190 | 0.02124 | -0.23% | 0.87x |
| 9 | DOT/USD | 36.520 | 0.6357 | -0.33% | 1.83x |
| 10 | SHIB/USD | 35.040 | 3.619e-06 | -0.14% | 0.83x |
| 11 | PONS/USD | 30.231 | 0.12 | +0.93% | 16.72x |
| 12 | W/USD | 29.709 | 0.00891 | -0.56% | 0.43x |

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

- Persisted scans: 2429; predictions: 21494; observations: 1471673.
- Matured sampled outcomes across 1/6/24/48h: 55454; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46394969185 · **Generation:** 2429 · **Legacy run:** 46394969185
**Main quote time:** 2026-11-30T09:59:13.709583+00:00 · **Legacy report time:** 2026-11-30T10:00:06.252528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.07667 | 78.16 | +0.18% | 3.81x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 2 | NEAR/USD | 2.9836 | 74.57 | +0.02% | 2.42x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0576843 | 71.98 | +0.24% | 11.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 66.2 | 70.69 | -0.39% | 2.58x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | RE/USD | 0.22064 | 58.99 | +1.61% | 0.65x | WEAK 44/100 | EXTREME 100/100 | Do nothing |
| 6 | PEPE/USD | 3.509e-06 | 54.63 | +0.03% | 1.49x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 7 | PONS/USD | 0.12 | 49.86 | +0.93% | 16.72x | STRONG 80/100 | HIGH 60/100 | Watch |
| 8 | SKY/USD | 0.04843 | 45.97 | -0.84% | 0.62x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | DOT/USD | 0.6357 | 43.19 | -0.33% | 1.83x | WEAK 42/100 | HIGH 66/100 | Watch |
| 10 | ZEREBRO/USD | 0.02124 | 40.74 | -0.23% | 0.87x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 11 | SHIB/USD | 3.619e-06 | 32.68 | -0.14% | 0.83x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | W/USD | 0.00891 | 21.19 | -0.56% | 0.43x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0576759 | 64.53 | +0.20% | 12.02x | 7617 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

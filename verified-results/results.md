# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:11:22.036755+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46513724562
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 239e4f513685d56eb426ff1f088aa5725cbf0806 (atomic ledger/results publication)
**Ledger generation:** 2494 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 782.69 | 98.901 | 81.458 | +4.30% | +0.49% | 7.21x | 7.3 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9849 | 70.019 | 60.622 | +1.04% | +0.64% | 1.62x | 3.4 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0580353 | 66.944 | 60.792 | +1.04% | +0.36% | 1.43x | 0.0 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04939 | 64.147 | 68.683 | +5.42% | -0.08% | 0.59x | 10.2 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7407 | 62.264 | 61.522 | +4.47% | +0.04% | 1.05x | 10.8 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | UNI/USD | 4.6935 | 59.809 | 40.864 | +0.97% | +0.79% | 9.35x | 4.3 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.498e-06 | 59.312 | 45.452 | +0.78% | +0.52% | 2.13x | 2.9 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6438 | 52.340 | 45.636 | +2.08% | +0.44% | 1.45x | 4.7 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.431 | 41.516 | 47.693 | +0.70% | +0.42% | 0.17x | 4.7 | 2026-11-30T21:11:15.628605+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.458 | 782.69 | +0.49% | 7.21x |
| 2 | SKY/USD | 68.683 | 0.04939 | -0.08% | 0.59x |
| 3 | TRUMP/USD | 61.522 | 0.7407 | +0.04% | 1.05x |
| 4 | XDG/USD | 60.792 | 0.0580353 | +0.36% | 1.43x |
| 5 | NEAR/USD | 60.622 | 2.9849 | +0.64% | 1.62x |
| 6 | AVAX/USD | 47.693 | 6.431 | +0.42% | 0.17x |
| 7 | DOT/USD | 45.636 | 0.6438 | +0.44% | 1.45x |
| 8 | PEPE/USD | 45.452 | 3.498e-06 | +0.52% | 2.13x |
| 9 | UNI/USD | 40.864 | 4.6935 | +0.79% | 9.35x |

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

- Persisted scans: 2494; predictions: 22235; observations: 1511288.
- Matured sampled outcomes across 1/6/24/48h: 58002; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46513724562 · **Generation:** 2494 · **Legacy run:** 46513724562
**Main quote time:** 2026-11-30T21:11:22.036755+00:00 · **Legacy report time:** 2026-11-30T21:12:10.897290+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 782.69 | 98.90 | +0.49% | 7.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9849 | 70.02 | +0.64% | 1.62x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0580353 | 66.94 | +0.36% | 1.43x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.04939 | 64.15 | -0.08% | 0.59x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 5 | TRUMP/USD | 0.7407 | 62.26 | +0.04% | 1.05x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 6 | UNI/USD | 4.6935 | 59.81 | +0.79% | 9.35x | STRONG 85/100 | HIGH 60/100 | Watch |
| 7 | PEPE/USD | 3.498e-06 | 59.31 | +0.52% | 2.13x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | DOT/USD ⭐ | 0.6438 | 52.34 | +0.44% | 1.45x | STRONG 81/100 | HIGH 60/100 | Watch |
| 9 | AVAX/USD | 6.431 | 41.52 | +0.42% | 0.17x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 785.59 | 94.47 | +0.49% | 7.21x | 24604 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD | 94.14 | 73.41 | +1.10% | 2.65x | 3408 | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0580825 | 65.12 | +0.36% | 1.43x | 7098 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.9918 | 61.02 | +0.64% | 1.62x | 12112 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 5 | DOT/USD ⭐ | 0.6448 | 56.59 | +0.44% | 1.45x | 9068 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ZEC/USD, NEAR/USD, XDG/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T03:33:47.741963+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47028054693
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 6b3bce44bcc704e739baa732aa16f87caad03c4d (atomic ledger/results publication)
**Ledger generation:** 2812 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 392.21 | 74.327 | 61.394 | +0.93% | -0.41% | 2.78x | 0.3 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.207 | 72.298 | 67.103 | +2.08% | +0.90% | 1.07x | 5.0 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 778.33 | 71.010 | 60.711 | +1.09% | -0.20% | 2.13x | 3.9 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6632 | 67.642 | 52.566 | +0.76% | +0.02% | 4.09x | 3.0 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 71.01 | 66.805 | 59.560 | +0.75% | +0.01% | 1.72x | 1.4 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1659.41 | 65.679 | 60.943 | +0.85% | -0.01% | 1.48x | 0.1 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.144732 | 64.060 | 49.509 | +0.77% | -0.09% | 2.84x | 6.6 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 59239.5 | 59.533 | 59.434 | +0.63% | -0.09% | 1.06x | 0.0 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | CT/USD | 0.1403 | 59.025 | 50.650 | +4.31% | +1.01% | 1.33x | 21.4 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | BNB/USD | 561.31 | 56.374 | 41.455 | +0.51% | -0.02% | 46.51x | 2.5 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DOT/USD | 0.6605 | 45.740 | 32.598 | +0.27% | -0.21% | 2.42x | 4.5 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.05011 | 37.046 | 33.787 | +0.26% | +0.06% | 1.30x | 4.0 | 2026-12-03T03:33:40.915809+00:00 | Not calibrated | WEAK 44/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 67.103 | 3.207 | +0.90% | 1.07x |
| 2 | XMR/USD | 61.394 | 392.21 | -0.41% | 2.78x |
| 3 | ETH/USD | 60.943 | 1659.41 | -0.01% | 1.48x |
| 4 | ZEC/USD | 60.711 | 778.33 | -0.20% | 2.13x |
| 5 | SOL/USD | 59.560 | 71.01 | +0.01% | 1.72x |
| 6 | XBT/USD | 59.434 | 59239.5 | -0.09% | 1.06x |
| 7 | SUI/USD | 52.566 | 0.6632 | +0.02% | 4.09x |
| 8 | CT/USD | 50.650 | 0.1403 | +1.01% | 1.33x |
| 9 | ADA/USD | 49.509 | 0.144732 | -0.09% | 2.84x |
| 10 | BNB/USD | 41.455 | 561.31 | -0.02% | 46.51x |
| 11 | HBAR/USD | 33.787 | 0.05011 | +0.06% | 1.30x |
| 12 | DOT/USD | 32.598 | 0.6605 | -0.21% | 2.42x |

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

- Persisted scans: 2812; predictions: 25785; observations: 1705409.
- Matured sampled outcomes across 1/6/24/48h: 71741; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 368 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47028054693 · **Generation:** 2812 · **Legacy run:** 47028054693
**Main quote time:** 2026-12-03T03:33:47.741963+00:00 · **Legacy report time:** 2026-12-03T03:34:47.912983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 392.21 | 74.33 | -0.41% | 2.78x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.207 | 72.30 | +0.90% | 1.07x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 778.33 | 71.01 | -0.20% | 2.13x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD | 0.6632 | 67.64 | +0.02% | 4.09x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 71.01 | 66.80 | +0.01% | 1.72x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1659.41 | 65.68 | -0.01% | 1.48x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.144732 | 64.06 | -0.09% | 2.84x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 59239.5 | 59.53 | -0.09% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | CT/USD ⭐ | 0.1403 | 59.03 | +1.01% | 1.33x | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 10 | BNB/USD | 561.31 | 56.37 | -0.02% | 46.51x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | DOT/USD | 0.6605 | 45.74 | -0.21% | 2.42x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 12 | HBAR/USD | 0.05011 | 37.05 | +0.06% | 1.30x | WEAK 44/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2092 | 73.35 | +0.90% | 1.07x | 17517 | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | CT/USD ⭐ | 0.1403 | 69.28 | +1.01% | 1.33x | 1947 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

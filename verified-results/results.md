# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T20:41:09.584373+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52167703340
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d632f489c65d7a21b07f38d79cbea7b3da0ac6b1 (atomic ledger/results publication)
**Ledger generation:** 5605 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003409 | 99.051 | 79.537 | +8.95% | +1.43% | 2.24x | 5.9 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04005 | 80.037 | 71.664 | +4.46% | -0.07% | 1.87x | 7.5 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1604.59 | 79.939 | 66.710 | +1.68% | -0.05% | 2.35x | 0.1 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 60.81 | 79.410 | 64.575 | +1.49% | -0.03% | 2.85x | 1.6 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 50100.1 | 69.638 | 66.378 | +1.63% | +0.01% | 1.32x | 0.0 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 70.12 | 69.474 | 54.902 | +0.91% | -0.09% | 3.94x | 2.9 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 4.6425 | 68.540 | 53.981 | +2.17% | -0.09% | 5.55x | 6.5 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XMR/USD | 402.84 | 67.076 | 71.876 | +3.53% | -0.22% | 0.63x | 15.6 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.7192 | 66.080 | 65.704 | +4.37% | +0.03% | 1.02x | 16.3 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 813.79 | 63.996 | 61.076 | +1.26% | -0.21% | 1.40x | 5.5 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 470.74 | 52.150 | 37.012 | +0.89% | +0.03% | 6.61x | 3.2 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | LTC/USD | 42.39 | 48.783 | 49.310 | +0.50% | +0.09% | 0.90x | 2.4 | 2026-12-27T20:41:01.785813+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 79.537 | 0.003409 | +1.43% | 2.24x |
| 2 | XMR/USD | 71.876 | 402.84 | -0.22% | 0.63x |
| 3 | NIGHT/USD | 71.664 | 0.04005 | -0.07% | 1.87x |
| 4 | ETH/USD | 66.710 | 1604.59 | -0.05% | 2.35x |
| 5 | XBT/USD | 66.378 | 50100.1 | +0.01% | 1.32x |
| 6 | DGAI/USD | 65.704 | 0.7192 | +0.03% | 1.02x |
| 7 | SOL/USD | 64.575 | 60.81 | -0.03% | 2.85x |
| 8 | ZEC/USD | 61.076 | 813.79 | -0.21% | 1.40x |
| 9 | HYPE/USD | 54.902 | 70.12 | -0.09% | 3.94x |
| 10 | UNI/USD | 53.981 | 4.6425 | -0.09% | 5.55x |
| 11 | LTC/USD | 49.310 | 42.39 | +0.09% | 0.90x |
| 12 | BNB/USD | 37.012 | 470.74 | +0.03% | 6.61x |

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

- Persisted scans: 5605; predictions: 54132; observations: 3384715.
- Matured sampled outcomes across 1/6/24/48h: 164226; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52167703340 · **Generation:** 5605 · **Legacy run:** 52167703340
**Main quote time:** 2026-12-27T20:41:09.584373+00:00 · **Legacy report time:** 2026-12-27T20:41:32.130688+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003409 | 99.05 | +1.43% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04005 | 80.04 | -0.07% | 1.87x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1604.59 | 79.94 | -0.05% | 2.35x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 60.81 | 79.41 | -0.03% | 2.85x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 50100.1 | 69.64 | +0.01% | 1.32x | STRONG 70/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 70.12 | 69.47 | -0.09% | 3.94x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 4.6425 | 68.54 | -0.09% | 5.55x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | XMR/USD | 402.84 | 67.08 | -0.22% | 0.63x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | DGAI/USD | 0.7192 | 66.08 | +0.03% | 1.02x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 813.79 | 64.00 | -0.21% | 1.40x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD | 470.74 | 52.15 | +0.03% | 6.61x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | LTC/USD | 42.39 | 48.78 | +0.09% | 0.90x | WEAK 44/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003419 | 92.88 | +1.43% | 2.24x | 4408 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

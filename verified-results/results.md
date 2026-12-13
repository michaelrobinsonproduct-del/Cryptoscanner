# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T20:01:08.143669+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49156167279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 199025ed992105f125e94d7640ed4bed3ebd8cc5 (atomic ledger/results publication)
**Ledger generation:** 4036 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.61 | 84.964 | 81.579 | +3.91% | +0.28% | 1.20x | 1.6 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78857 | 73.067 | 64.434 | +1.47% | -0.09% | 1.91x | 1.6 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 730.05 | 70.147 | 66.422 | +2.25% | +0.14% | 1.30x | 8.6 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5165 | 65.489 | 64.270 | +1.75% | -0.02% | 1.13x | 6.0 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LTC/USD | 40.41 | 61.752 | 63.381 | +1.43% | -0.20% | 0.94x | 2.5 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 57.79 | 56.931 | 62.717 | +1.23% | -0.12% | 0.48x | 1.7 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 47905.5 | 54.591 | 59.442 | +0.64% | -0.01% | 0.52x | 0.0 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.123859 | 47.534 | 47.673 | +0.77% | -0.16% | 1.07x | 1.3 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.124172 | 45.942 | 38.717 | +0.59% | -0.06% | 1.75x | 5.5 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480565 | 41.982 | 45.205 | +1.05% | +0.09% | 0.63x | 1.5 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5827 | 39.806 | 40.924 | +0.74% | +0.10% | 0.84x | 1.7 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5517 | 39.742 | 48.508 | +2.53% | -0.02% | 0.13x | 1.8 | 2026-12-13T20:01:00.124207+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.579 | 61.61 | +0.28% | 1.20x |
| 2 | ZEC/USD | 66.422 | 730.05 | +0.14% | 1.30x |
| 3 | XRP/USD | 64.434 | 0.78857 | -0.09% | 1.91x |
| 4 | NEAR/USD | 64.270 | 2.5165 | -0.02% | 1.13x |
| 5 | LTC/USD | 63.381 | 40.41 | -0.20% | 0.94x |
| 6 | SOL/USD | 62.717 | 57.79 | -0.12% | 0.48x |
| 7 | XBT/USD | 59.442 | 47905.5 | -0.01% | 0.52x |
| 8 | DOT/USD | 48.508 | 0.5517 | -0.02% | 0.13x |
| 9 | XLM/USD | 47.673 | 0.123859 | -0.16% | 1.07x |
| 10 | XDG/USD | 45.205 | 0.0480565 | +0.09% | 0.63x |
| 11 | SUI/USD | 40.924 | 0.5827 | +0.10% | 0.84x |
| 12 | ADA/USD | 38.717 | 0.124172 | -0.06% | 1.75x |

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

- Persisted scans: 4036; predictions: 38660; observations: 2442028.
- Matured sampled outcomes across 1/6/24/48h: 113827; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49156167279 · **Generation:** 4036 · **Legacy run:** 49156167279
**Main quote time:** 2026-12-13T20:01:08.143669+00:00 · **Legacy report time:** 2026-12-13T20:01:57.285302+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.61 | 84.96 | +0.28% | 1.20x | STRONG 87/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD | 0.78857 | 73.07 | -0.09% | 1.91x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD ⭐ | 730.05 | 70.15 | +0.14% | 1.30x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.5165 | 65.49 | -0.02% | 1.13x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | LTC/USD | 40.41 | 61.75 | -0.20% | 0.94x | WEAK 36/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 57.79 | 56.93 | -0.12% | 0.48x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XBT/USD | 47905.5 | 54.59 | -0.01% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XLM/USD | 0.123859 | 47.53 | -0.16% | 1.07x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | ADA/USD | 0.124172 | 45.94 | -0.06% | 1.75x | WEAK 43/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0480565 | 41.98 | +0.09% | 0.63x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5827 | 39.81 | +0.10% | 0.84x | WEAK 40/100 | HIGH 67/100 | Watch |
| 12 | DOT/USD | 0.5517 | 39.74 | -0.02% | 0.13x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.53 | 92.46 | +0.28% | 1.20x | 7854 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | XPL/USD | 0.02656 | 82.32 | +1.65% | 5.59x | 2437 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 3 | STRK/USD | 0.03888 | 80.83 | +0.10% | 6.68x | 2931 | STRONG 80/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD ⭐ | 728.72 | 71.52 | +0.14% | 1.30x | 10842 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

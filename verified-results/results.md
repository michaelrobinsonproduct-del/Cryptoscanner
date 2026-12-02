# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T04:53:08.534293+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46812628395
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 02ee7365a56c4fb4bc3001d3f4eaa116c6fe64e6 (atomic ledger/results publication)
**Ledger generation:** 2684 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CSPR/USD | 0.0017667 | 77.549 | 58.065 | +4.25% | +0.90% | 3.81x | 5.1 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PEAQ/USD | 0.02485 | 72.997 | 68.769 | +6.29% | +1.18% | 0.83x | 12.0 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | LTC/USD | 43.19 | 69.605 | 54.952 | +0.86% | -0.07% | 8.06x | 2.3 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 60096 | 69.355 | 60.388 | +0.77% | -0.07% | 1.93x | 0.0 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0592428 | 64.732 | 57.887 | +0.96% | -0.09% | 1.73x | 3.5 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRX/USD | 0.290298 | 62.275 | 47.419 | +0.70% | -0.03% | 3.10x | 1.3 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 399.75 | 60.519 | 67.484 | +2.98% | -0.08% | 0.34x | 16.8 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | QNT/USD | 144.87 | 58.281 | 40.642 | +1.03% | +0.53% | 3.27x | 4.8 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SOL/USD | 72.67 | 57.728 | 56.825 | +0.36% | -0.08% | 1.13x | 1.4 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1672.81 | 51.326 | 59.672 | +0.67% | -0.10% | 0.21x | 0.1 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.6696 | 51.050 | 55.461 | +0.34% | +0.13% | 0.49x | 1.5 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 8.97457 | 50.149 | 58.849 | +0.77% | +0.02% | 0.12x | 3.1 | 2026-12-02T04:53:02.319490+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEAQ/USD | 68.769 | 0.02485 | +1.18% | 0.83x |
| 2 | XMR/USD | 67.484 | 399.75 | -0.08% | 0.34x |
| 3 | XBT/USD | 60.388 | 60096 | -0.07% | 1.93x |
| 4 | ETH/USD | 59.672 | 1672.81 | -0.10% | 0.21x |
| 5 | LINK/USD | 58.849 | 8.97457 | +0.02% | 0.12x |
| 6 | CSPR/USD | 58.065 | 0.0017667 | +0.90% | 3.81x |
| 7 | XDG/USD | 57.887 | 0.0592428 | -0.09% | 1.73x |
| 8 | SOL/USD | 56.825 | 72.67 | -0.08% | 1.13x |
| 9 | SUI/USD | 55.461 | 0.6696 | +0.13% | 0.49x |
| 10 | LTC/USD | 54.952 | 43.19 | -0.07% | 8.06x |
| 11 | TRX/USD | 47.419 | 0.290298 | -0.03% | 3.10x |
| 12 | QNT/USD | 40.642 | 144.87 | +0.53% | 3.27x |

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

- Persisted scans: 2684; predictions: 24320; observations: 1627260.
- Matured sampled outcomes across 1/6/24/48h: 65844; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 276 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46812628395 · **Generation:** 2684 · **Legacy run:** 46812628395
**Main quote time:** 2026-12-02T04:53:08.534293+00:00 · **Legacy report time:** 2026-12-02T04:54:19.936768+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CSPR/USD ⭐ | 0.0017667 | 77.55 | +0.90% | 3.81x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PEAQ/USD | 0.02485 | 73.00 | +1.18% | 0.83x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 3 | LTC/USD | 43.19 | 69.61 | -0.07% | 8.06x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 60096 | 69.36 | -0.07% | 1.93x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0592428 | 64.73 | -0.09% | 1.73x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | TRX/USD | 0.290298 | 62.28 | -0.03% | 3.10x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 399.75 | 60.52 | -0.08% | 0.34x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | QNT/USD | 144.87 | 58.28 | +0.53% | 3.27x | STRONG 84/100 | HIGH 60/100 | Watch |
| 9 | SOL/USD | 72.67 | 57.73 | -0.08% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1672.81 | 51.33 | -0.10% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.6696 | 51.05 | +0.13% | 0.49x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 8.97457 | 50.15 | +0.02% | 0.12x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CSPR/USD ⭐ | 0.0017631 | 89.41 | +0.90% | 3.81x | 4363 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CSPR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

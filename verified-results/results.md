# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:13:14.423134+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46878293519
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2df8502f2e1c2372b63e31b1fd3a0a75f8e7cd99 (atomic ledger/results publication)
**Ledger generation:** 2726 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00928 | 87.189 | 82.787 | +7.66% | -0.64% | 1.76x | 10.8 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TON/USD | 1.012 | 79.038 | 60.026 | +4.33% | +0.80% | 47.97x | 9.9 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1681.62 | 72.186 | 63.383 | +1.20% | -0.04% | 1.90x | 0.1 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 59999.9 | 72.091 | 59.260 | +0.61% | -0.04% | 2.30x | 0.0 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 182.3681 | 65.930 | 51.551 | +0.41% | -0.12% | 8.39x | 6.2 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 149.23 | 65.174 | 64.564 | +4.07% | -1.05% | 1.59x | 5.4 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 53/100 | HIGH 65/100 | Watch | WATCH |
| 7 | LINK/USD | 8.96805 | 57.814 | 56.818 | +0.70% | -0.23% | 1.21x | 2.9 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRX/USD | 0.293765 | 56.293 | 52.432 | +1.90% | -0.04% | 1.40x | 0.0 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0591474 | 54.898 | 57.562 | +0.80% | -0.09% | 0.78x | 0.1 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.6721 | 54.421 | 57.020 | +0.72% | -0.12% | 0.80x | 1.5 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 2.9962 | 53.543 | 65.066 | +5.56% | -1.57% | 0.63x | 31.0 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3626.7 | 45.432 | 39.655 | +1.04% | +0.00% | 1.58x | 0.8 | 2026-12-02T12:13:06.070537+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.787 | 0.00928 | -0.64% | 1.76x |
| 2 | PIEVERSE/USD | 65.066 | 2.9962 | -1.57% | 0.63x |
| 3 | QNT/USD | 64.564 | 149.23 | -1.05% | 1.59x |
| 4 | ETH/USD | 63.383 | 1681.62 | -0.04% | 1.90x |
| 5 | TON/USD | 60.026 | 1.012 | +0.80% | 47.97x |
| 6 | XBT/USD | 59.260 | 59999.9 | -0.04% | 2.30x |
| 7 | XDG/USD | 57.562 | 0.0591474 | -0.09% | 0.78x |
| 8 | SUI/USD | 57.020 | 0.6721 | -0.12% | 0.80x |
| 9 | LINK/USD | 56.818 | 8.96805 | -0.23% | 1.21x |
| 10 | TRX/USD | 52.432 | 0.293765 | -0.04% | 1.40x |
| 11 | TAO/USD | 51.551 | 182.3681 | -0.12% | 8.39x |
| 12 | XAUT/USD | 39.655 | 3626.7 | +0.00% | 1.58x |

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

- Persisted scans: 2726; predictions: 24778; observations: 1652922.
- Matured sampled outcomes across 1/6/24/48h: 67793; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 308 (sampled only; not a success-rate estimate).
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

**Writer:** 46878293519 · **Generation:** 2726 · **Legacy run:** 46878293519
**Main quote time:** 2026-12-02T12:13:14.423134+00:00 · **Legacy report time:** 2026-12-02T12:14:20.885813+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00928 | 87.19 | -0.64% | 1.76x | MODERATE 59/100 | HIGH 67/100 | Watch |
| 2 | TON/USD ⭐ | 1.012 | 79.04 | +0.80% | 47.97x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ETH/USD | 1681.62 | 72.19 | -0.04% | 1.90x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 59999.9 | 72.09 | -0.04% | 2.30x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 182.3681 | 65.93 | -0.12% | 8.39x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD | 149.23 | 65.17 | -1.05% | 1.59x | MODERATE 53/100 | HIGH 65/100 | Watch |
| 7 | LINK/USD | 8.96805 | 57.81 | -0.23% | 1.21x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | TRX/USD | 0.293765 | 56.29 | -0.04% | 1.40x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0591474 | 54.90 | -0.09% | 0.78x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | SUI/USD | 0.6721 | 54.42 | -0.12% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | PIEVERSE/USD | 2.9962 | 53.54 | -1.57% | 0.63x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 12 | XAUT/USD | 3626.7 | 45.43 | +0.00% | 1.58x | MODERATE 58/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 1.012 | 83.20 | +0.80% | 47.97x | 2674 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | SENT/USD | 0.026395 | 75.56 | +0.53% | 5.85x | 5138 | STRONG 93/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

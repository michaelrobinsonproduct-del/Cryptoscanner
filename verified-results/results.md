# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:33:24.406677+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46871726779
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 77acf258171fbd3f1bcd3935c2c3edfe5d3f0fbf (atomic ledger/results publication)
**Ledger generation:** 2722 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 3.0749 | 82.518 | 74.866 | +8.34% | -1.47% | 11.33x | 23.1 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | QNT/USD | 148.7 | 76.144 | 62.184 | +3.70% | -0.21% | 3.69x | 4.7 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.0094 | 73.010 | 77.275 | +9.05% | +0.11% | 0.52x | 21.3 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ETH/USD | 1672.07 | 56.816 | 59.360 | +0.63% | +0.17% | 0.66x | 0.1 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0589159 | 56.492 | 53.722 | +0.40% | -0.13% | 1.34x | 1.9 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRX/USD | 0.293569 | 55.182 | 51.562 | +1.84% | -0.02% | 1.37x | 0.5 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07686 | 52.047 | 49.850 | +2.47% | -0.36% | 1.40x | 3.9 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 8 | LINK/USD | 8.94873 | 48.611 | 54.668 | +0.48% | -0.04% | 0.41x | 3.7 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SPX/USD | 0.2774 | 41.186 | 26.186 | +0.33% | +0.00% | 10.87x | 14.4 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | BLESS/USD | 0.01676 | 33.531 | 63.671 | +6.34% | -7.60% | 0.49x | 38.8 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | WEAK 7/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3625.8 | 31.988 | 39.779 | +1.02% | +0.14% | 0.15x | 0.3 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | SENT/USD | 0.025831 | 25.549 | 34.146 | +0.73% | -0.46% | 0.37x | 3.9 | 2026-12-02T11:33:17.716727+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.275 | 0.0094 | +0.11% | 0.52x |
| 2 | PIEVERSE/USD | 74.866 | 3.0749 | -1.47% | 11.33x |
| 3 | BLESS/USD | 63.671 | 0.01676 | -7.60% | 0.49x |
| 4 | QNT/USD | 62.184 | 148.7 | -0.21% | 3.69x |
| 5 | ETH/USD | 59.360 | 1672.07 | +0.17% | 0.66x |
| 6 | LINK/USD | 54.668 | 8.94873 | -0.04% | 0.41x |
| 7 | XDG/USD | 53.722 | 0.0589159 | -0.13% | 1.34x |
| 8 | TRX/USD | 51.562 | 0.293569 | -0.02% | 1.37x |
| 9 | CC/USD | 49.850 | 0.07686 | -0.36% | 1.40x |
| 10 | XAUT/USD | 39.779 | 3625.8 | +0.14% | 0.15x |
| 11 | SENT/USD | 34.146 | 0.025831 | -0.46% | 0.37x |
| 12 | SPX/USD | 26.186 | 0.2774 | +0.00% | 10.87x |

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

- Persisted scans: 2722; predictions: 24730; observations: 1650478.
- Matured sampled outcomes across 1/6/24/48h: 67617; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 305 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46871726779 · **Generation:** 2722 · **Legacy run:** 46871726779
**Main quote time:** 2026-12-02T11:33:24.406677+00:00 · **Legacy report time:** 2026-12-02T11:34:29.315011+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 3.0749 | 82.52 | -1.47% | 11.33x | MODERATE 61/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | QNT/USD | 148.7 | 76.14 | -0.21% | 3.69x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.0094 | 73.01 | +0.11% | 0.52x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 4 | ETH/USD | 1672.07 | 56.82 | +0.17% | 0.66x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD | 0.0589159 | 56.49 | -0.13% | 1.34x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | TRX/USD | 0.293569 | 55.18 | -0.02% | 1.37x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07686 | 52.05 | -0.36% | 1.40x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 8 | LINK/USD | 8.94873 | 48.61 | -0.04% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SPX/USD | 0.2774 | 41.19 | +0.00% | 10.87x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 10 | BLESS/USD | 0.01676 | 33.53 | -7.60% | 0.49x | WEAK 7/100 | EXTREME 92/100 | Do nothing |
| 11 | XAUT/USD | 3625.8 | 31.99 | +0.14% | 0.15x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | SENT/USD | 0.025831 | 25.55 | -0.46% | 0.37x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59788.7 | 56.84 | +0.11% | 1.37x | 143542 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

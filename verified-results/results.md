# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:53:34.390879+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46929002777
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3d61a843c05929b3e70045b6e2a2c1410b87d479 (atomic ledger/results publication)
**Ledger generation:** 2753 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07804 | 74.524 | 59.314 | +4.04% | +0.78% | 2.13x | 9.0 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1674.72 | 70.034 | 60.476 | +0.79% | +0.56% | 1.67x | 0.1 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 59852.1 | 63.918 | 57.525 | +0.36% | +0.43% | 1.42x | 0.0 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 148.68 | 63.420 | 62.006 | +3.68% | +0.31% | 0.99x | 6.1 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | MON/USD | 0.0089 | 61.316 | 61.093 | +3.25% | +0.34% | 0.85x | 11.2 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LINK/USD | 8.96268 | 61.214 | 53.709 | +0.64% | +0.46% | 1.52x | 4.4 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0590879 | 60.152 | 53.337 | +0.69% | +0.59% | 1.39x | 0.1 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | BILL/USD | 0.004696 | 59.879 | 69.836 | +10.13% | -2.11% | 1.06x | 12.7 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | WEAK 35/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.472e-06 | 58.097 | 39.323 | +0.46% | +0.75% | 2.78x | 5.8 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6724 | 57.665 | 54.485 | +0.76% | +0.64% | 1.00x | 1.5 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SENT/USD | 0.027084 | 55.867 | 62.422 | +5.61% | -0.15% | 0.42x | 16.6 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | ALGO/USD | 0.08069 | 51.159 | 33.480 | +0.57% | +0.54% | 3.42x | 6.2 | 2026-12-02T16:53:25.859117+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BILL/USD | 69.836 | 0.004696 | -2.11% | 1.06x |
| 2 | SENT/USD | 62.422 | 0.027084 | -0.15% | 0.42x |
| 3 | QNT/USD | 62.006 | 148.68 | +0.31% | 0.99x |
| 4 | MON/USD | 61.093 | 0.0089 | +0.34% | 0.85x |
| 5 | ETH/USD | 60.476 | 1674.72 | +0.56% | 1.67x |
| 6 | CC/USD | 59.314 | 0.07804 | +0.78% | 2.13x |
| 7 | XBT/USD | 57.525 | 59852.1 | +0.43% | 1.42x |
| 8 | SUI/USD | 54.485 | 0.6724 | +0.64% | 1.00x |
| 9 | LINK/USD | 53.709 | 8.96268 | +0.46% | 1.52x |
| 10 | XDG/USD | 53.337 | 0.0590879 | +0.59% | 1.39x |
| 11 | PEPE/USD | 39.323 | 3.472e-06 | +0.75% | 2.78x |
| 12 | ALGO/USD | 33.480 | 0.08069 | +0.54% | 3.42x |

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

- Persisted scans: 2753; predictions: 25102; observations: 1669419.
- Matured sampled outcomes across 1/6/24/48h: 69037; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46929002777 · **Generation:** 2753 · **Legacy run:** 46929002777
**Main quote time:** 2026-12-02T16:53:34.390879+00:00 · **Legacy report time:** 2026-12-02T16:54:37.397754+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07804 | 74.52 | +0.78% | 2.13x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1674.72 | 70.03 | +0.56% | 1.67x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 59852.1 | 63.92 | +0.43% | 1.42x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 148.68 | 63.42 | +0.31% | 0.99x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | MON/USD | 0.0089 | 61.32 | +0.34% | 0.85x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 6 | LINK/USD | 8.96268 | 61.21 | +0.46% | 1.52x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0590879 | 60.15 | +0.59% | 1.39x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | BILL/USD | 0.004696 | 59.88 | -2.11% | 1.06x | WEAK 35/100 | EXTREME 90/100 | Do nothing |
| 9 | PEPE/USD | 3.472e-06 | 58.10 | +0.75% | 2.78x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.6724 | 57.67 | +0.64% | 1.00x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | SENT/USD | 0.027084 | 55.87 | -0.15% | 0.42x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 12 | ALGO/USD | 0.08069 | 51.16 | +0.54% | 3.42x | STRONG 81/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07796 | 81.53 | +0.78% | 2.13x | 5078 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | USELESS/USD | 0.09683 | 77.20 | +1.16% | 1.01x | 3062 | MODERATE 59/100 | EXTREME 89/100 | Do nothing |
| 3 | TAO/USD | 184.0336 | 66.81 | +0.84% | 3.80x | 5128 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1674.07 | 65.24 | +0.56% | 1.67x | 41650 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 59824.4 | 58.74 | +0.43% | 1.42x | 128337 | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0590879 | 56.26 | +0.59% | 1.39x | 6006 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ETH/USD, XBT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:48:37.518224+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46934424788
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8f9dd47e4b363e48884db44d78795b21bff32440 (atomic ledger/results publication)
**Ledger generation:** 2759 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEUS/USD | 0.00541 | 95.643 | 63.630 | +7.34% | +3.40% | 2.75x | 37.2 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | BILL/USD | 0.004743 | 69.644 | 71.250 | +11.23% | -0.84% | 1.26x | 10.5 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | CC/USD | 0.07756 | 68.757 | 54.883 | +3.40% | +0.35% | 2.21x | 9.0 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1205 | 68.089 | 55.761 | +4.15% | +2.19% | 1.14x | 8.3 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LINK/USD | 8.96091 | 67.176 | 51.424 | +0.62% | +0.15% | 3.86x | 2.6 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SPACE/USD | 0.006617 | 62.813 | 72.142 | +8.16% | -1.04% | 0.59x | 9.1 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | WEAK 36/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.026789 | 56.999 | 58.584 | +4.46% | -0.30% | 0.99x | 8.2 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1667.15 | 56.807 | 57.287 | +0.33% | +0.17% | 0.87x | 0.1 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.09983 | 56.250 | 65.263 | +7.96% | -0.48% | 0.34x | 33.1 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | RARE/USD | 0.01104 | 54.467 | 62.829 | +6.36% | -0.18% | 0.25x | 27.3 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3638.5 | 53.892 | 42.446 | +1.37% | +0.12% | 2.09x | 0.3 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | TRX/USD | 0.29086 | 53.849 | 45.687 | +0.90% | -0.04% | 1.83x | 0.9 | 2026-12-02T17:48:29.880327+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.142 | 0.006617 | -1.04% | 0.59x |
| 2 | BILL/USD | 71.250 | 0.004743 | -0.84% | 1.26x |
| 3 | USELESS/USD | 65.263 | 0.09983 | -0.48% | 0.34x |
| 4 | ZEUS/USD | 63.630 | 0.00541 | +3.40% | 2.75x |
| 5 | RARE/USD | 62.829 | 0.01104 | -0.18% | 0.25x |
| 6 | SENT/USD | 58.584 | 0.026789 | -0.30% | 0.99x |
| 7 | ETH/USD | 57.287 | 1667.15 | +0.17% | 0.87x |
| 8 | PONS/USD | 55.761 | 0.1205 | +2.19% | 1.14x |
| 9 | CC/USD | 54.883 | 0.07756 | +0.35% | 2.21x |
| 10 | LINK/USD | 51.424 | 8.96091 | +0.15% | 3.86x |
| 11 | TRX/USD | 45.687 | 0.29086 | -0.04% | 1.83x |
| 12 | XAUT/USD | 42.446 | 3638.5 | +0.12% | 2.09x |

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

- Persisted scans: 2759; predictions: 25174; observations: 1673079.
- Matured sampled outcomes across 1/6/24/48h: 69290; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 328 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46934424788 · **Generation:** 2759 · **Legacy run:** 46934424788
**Main quote time:** 2026-12-02T17:48:37.518224+00:00 · **Legacy report time:** 2026-12-02T17:49:51.705511+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEUS/USD ⭐ | 0.00541 | 95.64 | +3.40% | 2.75x | STRONG 98/100 | VERY_HIGH 77/100 | Watch |
| 2 | BILL/USD | 0.004743 | 69.64 | -0.84% | 1.26x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 3 | CC/USD ⭐ | 0.07756 | 68.76 | +0.35% | 2.21x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1205 | 68.09 | +2.19% | 1.14x | STRONG 79/100 | VERY_HIGH 74/100 | Watch |
| 5 | LINK/USD | 8.96091 | 67.18 | +0.15% | 3.86x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | SPACE/USD | 0.006617 | 62.81 | -1.04% | 0.59x | WEAK 36/100 | EXTREME 85/100 | Do nothing |
| 7 | SENT/USD | 0.026789 | 57.00 | -0.30% | 0.99x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | ETH/USD | 1667.15 | 56.81 | +0.17% | 0.87x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 9 | USELESS/USD | 0.09983 | 56.25 | -0.48% | 0.34x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 10 | RARE/USD | 0.01104 | 54.47 | -0.18% | 0.25x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 11 | XAUT/USD | 3638.5 | 53.89 | +0.12% | 2.09x | STRONG 72/100 | HIGH 60/100 | Watch |
| 12 | TRX/USD | 0.29086 | 53.85 | -0.04% | 1.83x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEUS/USD ⭐ | 0.0054 | 89.33 | +3.40% | 2.75x | 21435 | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 2 | CC/USD ⭐ | 0.07759 | 72.54 | +0.35% | 2.21x | 5099 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.1205 | 71.04 | +2.19% | 1.14x | 1847 | STRONG 81/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ZEUS/USD, CC/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

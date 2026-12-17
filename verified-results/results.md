# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T22:45:31.181477+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50174954323
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eaab57ed6d00db1b53e419822f8090e24189b20c (atomic ledger/results publication)
**Ledger generation:** 4532 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5707 | 114.037 | 99.124 | +8.31% | -0.02% | 16.57x | 1.8 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ADA/USD | 0.128921 | 112.270 | 96.898 | +7.03% | +0.07% | 3.11x | 6.2 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 57.3 | 110.634 | 94.847 | +5.82% | +0.16% | 4.16x | 1.7 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1473.95 | 106.767 | 99.966 | +8.47% | +0.10% | 1.63x | 0.1 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.59361 | 105.426 | 98.256 | +9.17% | -0.18% | 1.80x | 3.5 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77266 | 99.585 | 93.082 | +5.45% | +0.11% | 1.59x | 0.1 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 45732 | 99.564 | 82.860 | +3.98% | +0.34% | 4.03x | 0.0 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XLM/USD | 0.121767 | 98.652 | 97.864 | +7.36% | +0.63% | 0.76x | 4.3 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 162.6803 | 97.230 | 97.435 | +7.58% | -0.05% | 1.00x | 5.1 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XMR/USD | 368.23 | 94.628 | 97.688 | +7.17% | +0.04% | 0.67x | 4.6 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.997 | 94.091 | 78.088 | +5.53% | +0.20% | 3.14x | 1.7 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XDG/USD | 0.046671 | 93.870 | 92.357 | +6.01% | +0.10% | 1.10x | 0.2 | 2026-12-17T22:45:25.427946+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1473.95 | +0.10% | 1.63x |
| 2 | SUI/USD | 99.124 | 0.5707 | -0.02% | 16.57x |
| 3 | LINK/USD | 98.256 | 7.59361 | -0.18% | 1.80x |
| 4 | XLM/USD | 97.864 | 0.121767 | +0.63% | 0.76x |
| 5 | XMR/USD | 97.688 | 368.23 | +0.04% | 0.67x |
| 6 | TAO/USD | 97.435 | 162.6803 | -0.05% | 1.00x |
| 7 | ADA/USD | 96.898 | 0.128921 | +0.07% | 3.11x |
| 8 | SOL/USD | 94.847 | 57.3 | +0.16% | 4.16x |
| 9 | XRP/USD | 93.082 | 0.77266 | +0.11% | 1.59x |
| 10 | XDG/USD | 92.357 | 0.046671 | +0.10% | 1.10x |
| 11 | XBT/USD | 82.860 | 45732 | +0.34% | 4.03x |
| 12 | AVAX/USD | 78.088 | 5.997 | +0.20% | 3.14x |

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

- Persisted scans: 4532; predictions: 44256; observations: 2739167.
- Matured sampled outcomes across 1/6/24/48h: 131586; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 987 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50174954323 · **Generation:** 4532 · **Legacy run:** 50174954323
**Main quote time:** 2026-12-17T22:45:31.181477+00:00 · **Legacy report time:** 2026-12-17T22:45:59.395445+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5707 | 114.04 | -0.02% | 16.57x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ADA/USD ⭐ | 0.128921 | 112.27 | +0.07% | 3.11x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 57.3 | 110.63 | +0.16% | 4.16x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1473.95 | 106.77 | +0.10% | 1.63x | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.59361 | 105.43 | -0.18% | 1.80x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.77266 | 99.59 | +0.11% | 1.59x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 45732 | 99.56 | +0.34% | 4.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XLM/USD | 0.121767 | 98.65 | +0.63% | 0.76x | STRONG 79/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 162.6803 | 97.23 | -0.05% | 1.00x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 10 | XMR/USD | 368.23 | 94.63 | +0.04% | 0.67x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD ⭐ | 5.997 | 94.09 | +0.20% | 3.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | XDG/USD ⭐ | 0.046671 | 93.87 | +0.10% | 1.10x | STRONG 82/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.129022 | 100.00 | +0.07% | 3.11x | 10883 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1472.99 | 100.00 | +0.10% | 1.63x | 51615 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 57.26 | 100.00 | +0.16% | 4.16x | 31922 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 45719.1 | 100.00 | +0.34% | 4.03x | 164739 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77298 | 100.00 | +0.11% | 1.59x | 39269 | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.046671 | 97.89 | +0.10% | 1.10x | 9352 | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 41.89 | 96.93 | +0.29% | 1.21x | 19332 | STRONG 83/100 | HIGH 62/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.997 | 96.41 | +0.20% | 3.14x | 4338 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ZEC/USD | 673.06 | 95.68 | +0.08% | 4.70x | 22978 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, SOL/USD, ETH/USD, XRP/USD, XBT/USD, AVAX/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

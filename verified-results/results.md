# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T08:13:22.886719+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46838747495
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 38a9e2da814ed95742caded71f94f4d4942ca551 (atomic ledger/results publication)
**Ledger generation:** 2704 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 150.77 | 93.278 | 70.388 | +5.14% | +1.58% | 5.43x | 7.3 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0598357 | 84.981 | 66.813 | +1.97% | +0.63% | 4.66x | 0.2 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1684.91 | 83.376 | 64.769 | +1.40% | +0.72% | 4.81x | 0.1 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.6763 | 82.597 | 63.272 | +1.35% | +0.86% | 62.29x | 1.5 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 73.28 | 82.129 | 62.728 | +1.20% | +0.88% | 5.64x | 1.4 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | FIGHT/USD | 0.0261 | 81.772 | 67.933 | +4.36% | -0.23% | 3.42x | 23.0 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XBT/USD | 60306 | 79.949 | 62.852 | +1.12% | +0.42% | 8.41x | 0.0 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XRP/USD | 0.95199 | 77.850 | 59.075 | +0.59% | +0.76% | 4.40x | 0.1 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ADA/USD | 0.149819 | 76.559 | 56.685 | +1.07% | +0.97% | 20.37x | 0.1 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | MON/USD | 0.00933 | 72.405 | 75.273 | +8.24% | -0.11% | 0.77x | 21.4 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.469e-06 | 60.834 | 42.790 | +0.38% | +0.61% | 5.12x | 5.8 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BNB/USD | 570.44 | 59.115 | 42.706 | +0.86% | +0.40% | 2.44x | 0.5 | 2026-12-02T08:13:14.167925+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.273 | 0.00933 | -0.11% | 0.77x |
| 2 | QNT/USD | 70.388 | 150.77 | +1.58% | 5.43x |
| 3 | FIGHT/USD | 67.933 | 0.0261 | -0.23% | 3.42x |
| 4 | XDG/USD | 66.813 | 0.0598357 | +0.63% | 4.66x |
| 5 | ETH/USD | 64.769 | 1684.91 | +0.72% | 4.81x |
| 6 | SUI/USD | 63.272 | 0.6763 | +0.86% | 62.29x |
| 7 | XBT/USD | 62.852 | 60306 | +0.42% | 8.41x |
| 8 | SOL/USD | 62.728 | 73.28 | +0.88% | 5.64x |
| 9 | XRP/USD | 59.075 | 0.95199 | +0.76% | 4.40x |
| 10 | ADA/USD | 56.685 | 0.149819 | +0.97% | 20.37x |
| 11 | PEPE/USD | 42.790 | 3.469e-06 | +0.61% | 5.12x |
| 12 | BNB/USD | 42.706 | 570.44 | +0.40% | 2.44x |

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

- Persisted scans: 2704; predictions: 24545; observations: 1639480.
- Matured sampled outcomes across 1/6/24/48h: 66739; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 291 (sampled only; not a success-rate estimate).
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

**Writer:** 46838747495 · **Generation:** 2704 · **Legacy run:** 46838747495
**Main quote time:** 2026-12-02T08:13:22.886719+00:00 · **Legacy report time:** 2026-12-02T08:14:37.607612+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 150.77 | 93.28 | +1.58% | 5.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0598357 | 84.98 | +0.63% | 4.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1684.91 | 83.38 | +0.72% | 4.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6763 | 82.60 | +0.86% | 62.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 73.28 | 82.13 | +0.88% | 5.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | FIGHT/USD | 0.0261 | 81.77 | -0.23% | 3.42x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 7 | XBT/USD ⭐ | 60306 | 79.95 | +0.42% | 8.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD ⭐ | 0.95199 | 77.85 | +0.76% | 4.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ADA/USD | 0.149819 | 76.56 | +0.97% | 20.37x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | MON/USD | 0.00933 | 72.40 | -0.11% | 0.77x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | PEPE/USD | 3.469e-06 | 60.83 | +0.61% | 5.12x | STRONG 85/100 | HIGH 55/100 | Watch |
| 12 | BNB/USD | 570.44 | 59.11 | +0.40% | 2.44x | STRONG 85/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 150.77 | 89.32 | +1.58% | 5.43x | 5615 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0598267 | 84.17 | +0.63% | 4.66x | 6792 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1684.73 | 78.71 | +0.72% | 4.81x | 46912 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6763 | 75.56 | +0.86% | 62.29x | 5315 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 60279.1 | 74.16 | +0.42% | 8.41x | 152110 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 73.24 | 73.67 | +0.88% | 5.64x | 45187 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.95191 | 69.03 | +0.76% | 4.40x | 21656 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** QNT/USD, XDG/USD, ETH/USD, SUI/USD, SOL/USD, XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

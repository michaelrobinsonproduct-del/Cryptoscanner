# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:43:04.531272+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51048042163
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4c8784057728f138139fc4ea334dd0ad9905909 (atomic ledger/results publication)
**Ledger generation:** 5012 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10306 | 100.443 | 93.201 | +6.92% | +1.65% | 0.90x | 13.6 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15403 | 85.023 | 78.287 | +4.30% | +0.26% | 1.55x | 13.6 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.08459 | 82.768 | 72.297 | +5.39% | +2.25% | 0.92x | 7.1 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.74119 | 71.242 | 63.846 | +5.21% | +1.15% | 1.17x | 33.0 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2504 | 60.026 | 70.026 | +4.73% | -5.62% | 3.05x | 4.0 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45432.6 | 59.826 | 61.753 | +0.97% | +0.06% | 0.78x | 0.0 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 615.8 | 56.508 | 60.994 | +1.08% | +0.19% | 0.46x | 3.1 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BCH/USD | 177.77 | 55.337 | 40.196 | +0.75% | +0.03% | 4.26x | 3.4 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 9 | LTC/USD | 42.16 | 53.325 | 56.334 | +1.20% | -0.07% | 0.73x | 4.7 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 65.89 | 52.597 | 61.976 | +1.10% | +0.05% | 0.04x | 1.5 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 116.85 | 51.979 | 40.080 | +1.02% | -0.57% | 2.48x | 5.1 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.278821 | 44.297 | 50.667 | +0.50% | -0.01% | 0.37x | 0.0 | 2026-12-22T11:42:55.922450+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.201 | 0.10306 | +1.65% | 0.90x |
| 2 | ONDO/USD | 78.287 | 0.15403 | +0.26% | 1.55x |
| 3 | CC/USD | 72.297 | 0.08459 | +2.25% | 0.92x |
| 4 | WLD/USD | 70.026 | 0.2504 | -5.62% | 3.05x |
| 5 | DGAI/USD | 63.846 | 0.74119 | +1.15% | 1.17x |
| 6 | HYPE/USD | 61.976 | 65.89 | +0.05% | 0.04x |
| 7 | XBT/USD | 61.753 | 45432.6 | +0.06% | 0.78x |
| 8 | ZEC/USD | 60.994 | 615.8 | +0.19% | 0.46x |
| 9 | LTC/USD | 56.334 | 42.16 | -0.07% | 0.73x |
| 10 | TRX/USD | 50.667 | 0.278821 | -0.01% | 0.37x |
| 11 | BCH/USD | 40.196 | 177.77 | +0.03% | 4.26x |
| 12 | QNT/USD | 40.080 | 116.85 | -0.57% | 2.48x |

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

- Persisted scans: 5012; predictions: 48799; observations: 3028145.
- Matured sampled outcomes across 1/6/24/48h: 142922; gap abstentions: 48845. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51048042163 · **Generation:** 5012 · **Legacy run:** 51048042163
**Main quote time:** 2026-12-22T11:43:04.531272+00:00 · **Legacy report time:** 2026-12-22T11:43:38.147723+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10306 | 100.44 | +1.65% | 0.90x | STRONG 75/100 | HIGH 68/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15403 | 85.02 | +0.26% | 1.55x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD | 0.08459 | 82.77 | +2.25% | 0.92x | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.74119 | 71.24 | +1.15% | 1.17x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 5 | WLD/USD | 0.2504 | 60.03 | -5.62% | 3.05x | MODERATE 60/100 | HIGH 65/100 | Do nothing |
| 6 | XBT/USD | 45432.6 | 59.83 | +0.06% | 0.78x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 615.8 | 56.51 | +0.19% | 0.46x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | BCH/USD | 177.77 | 55.34 | +0.03% | 4.26x | STRONG 73/100 | HIGH 60/100 | Watch |
| 9 | LTC/USD | 42.16 | 53.33 | -0.07% | 0.73x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HYPE/USD | 65.89 | 52.60 | +0.05% | 0.04x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 116.85 | 51.98 | -0.57% | 2.48x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD | 0.278821 | 44.30 | -0.01% | 0.37x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1545 | 87.95 | +0.26% | 1.55x | 30391 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.74126 | 82.43 | +1.15% | 1.17x | 41866 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ONDO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

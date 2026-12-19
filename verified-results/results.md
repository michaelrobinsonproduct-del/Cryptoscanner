# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T01:31:44.160069+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50424745494
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98449c40e1ade9ad9311dc9f3d5cc85abd62b9db (atomic ledger/results publication)
**Ledger generation:** 4636 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 367.39 | 88.505 | 69.067 | +2.63% | +0.89% | 4.01x | 8.7 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 46674.7 | 79.671 | 67.346 | +2.13% | +1.01% | 1.73x | 5.2 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 59.41 | 78.387 | 75.028 | +2.98% | +0.71% | 0.98x | 1.7 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03732 | 77.670 | 73.929 | +4.01% | +1.45% | 0.65x | 2.7 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEPE/USD | 4.159e-06 | 75.562 | 82.995 | +5.05% | -0.02% | 0.27x | 9.6 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6045 | 74.829 | 68.164 | +2.35% | +0.73% | 1.30x | 6.6 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 168.898 | 73.894 | 71.735 | +2.85% | -0.10% | 1.27x | 6.4 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1552.8 | 71.466 | 71.173 | +2.52% | +0.64% | 0.71x | 3.0 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 450.71 | 69.087 | 50.399 | +1.90% | +0.74% | 2.58x | 6.2 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4043 | 68.464 | 63.717 | +2.14% | +0.60% | 1.17x | 12.5 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.049397 | 67.867 | 64.334 | +3.15% | +0.80% | 0.95x | 4.8 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78567 | 66.861 | 67.735 | +2.03% | +0.70% | 0.56x | 2.9 | 2026-12-19T01:31:37.933062+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 82.995 | 4.159e-06 | -0.02% | 0.27x |
| 2 | SOL/USD | 75.028 | 59.41 | +0.71% | 0.98x |
| 3 | NIGHT/USD | 73.929 | 0.03732 | +1.45% | 0.65x |
| 4 | TAO/USD | 71.735 | 168.898 | -0.10% | 1.27x |
| 5 | ETH/USD | 71.173 | 1552.8 | +0.64% | 0.71x |
| 6 | XMR/USD | 69.067 | 367.39 | +0.89% | 4.01x |
| 7 | SUI/USD | 68.164 | 0.6045 | +0.73% | 1.30x |
| 8 | XRP/USD | 67.735 | 0.78567 | +0.70% | 0.56x |
| 9 | XBT/USD | 67.346 | 46674.7 | +1.01% | 1.73x |
| 10 | XDG/USD | 64.334 | 0.049397 | +0.80% | 0.95x |
| 11 | NEAR/USD | 63.717 | 2.4043 | +0.60% | 1.17x |
| 12 | BNB/USD | 50.399 | 450.71 | +0.74% | 2.58x |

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

- Persisted scans: 4636; predictions: 45496; observations: 2801611.
- Matured sampled outcomes across 1/6/24/48h: 135034; gap abstentions: 43030. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50424745494 · **Generation:** 4636 · **Legacy run:** 50424745494
**Main quote time:** 2026-12-19T01:31:44.160069+00:00 · **Legacy report time:** 2026-12-19T01:32:20.732386+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 367.39 | 88.50 | +0.89% | 4.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46674.7 | 79.67 | +1.01% | 1.73x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD | 59.41 | 78.39 | +0.71% | 0.98x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.03732 | 77.67 | +1.45% | 0.65x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEPE/USD | 4.159e-06 | 75.56 | -0.02% | 0.27x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6045 | 74.83 | +0.73% | 1.30x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD | 168.898 | 73.89 | -0.10% | 1.27x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1552.8 | 71.47 | +0.64% | 0.71x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 450.71 | 69.09 | +0.74% | 2.58x | STRONG 90/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD ⭐ | 2.4043 | 68.46 | +0.60% | 1.17x | STRONG 74/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.049397 | 67.87 | +0.80% | 0.95x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.78567 | 66.86 | +0.70% | 0.56x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 367.61 | 79.98 | +0.89% | 4.01x | 10976 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46699.7 | 79.26 | +1.01% | 1.73x | 178481 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD | 1.2175 | 75.65 | +2.22% | 1.62x | 2912 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6039 | 72.49 | +0.73% | 1.30x | 6550 | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.407 | 66.55 | +0.60% | 1.17x | 14009 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, XBT/USD, SUI/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

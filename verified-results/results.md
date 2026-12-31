# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T14:41:14.378400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52982727999
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9fc1702de01e69d09936f9aba079d206ceb5dde (atomic ledger/results publication)
**Ledger generation:** 6059 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.98 | 115.286 | 98.590 | +7.27% | +0.34% | 3.09x | 2.8 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.08065 | 91.742 | 87.591 | +9.59% | -0.39% | 1.61x | 24.8 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZEC/USD | 1050.19 | 91.196 | 96.042 | +7.89% | -0.60% | 0.81x | 7.9 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 4 | DRV/USD | 0.33065 | 90.534 | 75.246 | +6.35% | +0.06% | 2.80x | 7.0 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ETH/USD | 1645.92 | 82.638 | 76.757 | +3.22% | +0.56% | 1.31x | 1.6 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003696 | 81.794 | 86.879 | +6.15% | -0.27% | 0.63x | 10.8 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | CC/USD | 0.10116 | 81.393 | 81.063 | +3.94% | +0.57% | 0.75x | 3.0 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 62.49 | 81.295 | 79.021 | +3.55% | +0.22% | 1.11x | 1.6 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.6525 | 80.183 | 79.620 | +4.06% | -0.17% | 1.14x | 7.5 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ACU/USD | 0.1126 | 79.160 | 75.950 | +7.14% | -1.32% | 1.98x | 8.9 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 11 | XBT/USD | 51028.4 | 77.541 | 70.139 | +2.16% | +0.81% | 1.33x | 0.0 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XMR/USD | 401.48 | 73.298 | 56.197 | +1.26% | +0.42% | 7.80x | 4.7 | 2026-12-31T14:41:08.257055+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.590 | 70.98 | +0.34% | 3.09x |
| 2 | ZEC/USD | 96.042 | 1050.19 | -0.60% | 0.81x |
| 3 | STRK/USD | 87.591 | 0.08065 | -0.39% | 1.61x |
| 4 | PUMP/USD | 86.879 | 0.003696 | -0.27% | 0.63x |
| 5 | CC/USD | 81.063 | 0.10116 | +0.57% | 0.75x |
| 6 | NEAR/USD | 79.620 | 2.6525 | -0.17% | 1.14x |
| 7 | SOL/USD | 79.021 | 62.49 | +0.22% | 1.11x |
| 8 | ETH/USD | 76.757 | 1645.92 | +0.56% | 1.31x |
| 9 | ACU/USD | 75.950 | 0.1126 | -1.32% | 1.98x |
| 10 | DRV/USD | 75.246 | 0.33065 | +0.06% | 2.80x |
| 11 | XBT/USD | 70.139 | 51028.4 | +0.81% | 1.33x |
| 12 | XMR/USD | 56.197 | 401.48 | +0.42% | 7.80x |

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

- Persisted scans: 6059; predictions: 58728; observations: 3659237.
- Matured sampled outcomes across 1/6/24/48h: 180818; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1267 (sampled only; not a success-rate estimate).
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

**Writer:** 52982727999 · **Generation:** 6059 · **Legacy run:** 52982727999
**Main quote time:** 2026-12-31T14:41:14.378400+00:00 · **Legacy report time:** 2026-12-31T14:42:03.805878+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.98 | 115.29 | +0.34% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.08065 | 91.74 | -0.39% | 1.61x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZEC/USD | 1050.19 | 91.20 | -0.60% | 0.81x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 4 | DRV/USD | 0.33065 | 90.53 | +0.06% | 2.80x | STRONG 90/100 | HIGH 60/100 | Watch |
| 5 | ETH/USD ⭐ | 1645.92 | 82.64 | +0.56% | 1.31x | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.003696 | 81.79 | -0.27% | 0.63x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 7 | CC/USD | 0.10116 | 81.39 | +0.57% | 0.75x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD ⭐ | 62.49 | 81.29 | +0.22% | 1.11x | STRONG 86/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.6525 | 80.18 | -0.17% | 1.14x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 10 | ACU/USD | 0.1126 | 79.16 | -1.32% | 1.98x | MODERATE 60/100 | VERY_HIGH 70/100 | Do nothing |
| 11 | XBT/USD ⭐ | 51028.4 | 77.54 | +0.81% | 1.33x | STRONG 94/100 | HIGH 55/100 | Watch |
| 12 | XMR/USD | 401.48 | 73.30 | +0.42% | 7.80x | STRONG 92/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.98 | 100.00 | +0.34% | 3.09x | 17876 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.44 | 91.49 | +0.22% | 1.11x | 38071 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1645 | 89.59 | +0.56% | 1.31x | 50186 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5691 | 82.73 | +0.05% | 5.14x | 8239 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 51003 | 81.01 | +0.81% | 1.33x | 175989 | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | AERO/USD | 0.4387 | 80.57 | +0.21% | 2.78x | 3634 | STRONG 90/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, ETH/USD, SOL/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T20:18:48.070314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47193811938
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7264450003cc82a176b15ac1014c6ea8c46d6525 (atomic ledger/results publication)
**Ledger generation:** 2904 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3181 | 120.981 | 90.431 | +5.62% | +3.11% | 2.51x | 7.8 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05064 | 100.952 | 95.664 | +6.21% | +0.90% | 1.08x | 2.0 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8127 | 92.476 | 71.046 | +4.78% | +1.29% | 2.95x | 7.4 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | INJ/USD | 6.193 | 88.831 | 69.796 | +2.81% | +2.32% | 1.75x | 9.7 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PAXG/USD | 3738.26 | 84.850 | 75.080 | +3.00% | -0.11% | 2.03x | 1.8 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRIA/USD | 0.00261 | 81.813 | 56.710 | +8.48% | +2.81% | 2.11x | 38.4 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.5421 | 77.960 | 85.958 | +5.37% | -0.70% | 0.55x | 0.6 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 64.64 | 68.312 | 57.585 | +0.70% | +3.00% | 0.57x | 4.6 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | XPL/USD | 0.04609 | 66.349 | 42.611 | +1.41% | +1.75% | 15.55x | 2.2 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 10 | SHX/USD | 0.00336 | 61.203 | 61.043 | +5.00% | +0.54% | 0.75x | 11.9 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | XAUT/USD | 3734.6 | 56.624 | 64.178 | +2.82% | -0.03% | 0.26x | 0.3 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BAT/USD | 0.07117 | 54.498 | 31.991 | +0.48% | +1.50% | 2.52x | 7.0 | 2026-12-03T20:18:43.268500+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.664 | 0.05064 | +0.90% | 1.08x |
| 2 | NEAR/USD | 90.431 | 3.3181 | +3.11% | 2.51x |
| 3 | PEARL/USD | 85.958 | 1.5421 | -0.70% | 0.55x |
| 4 | PAXG/USD | 75.080 | 3738.26 | -0.11% | 2.03x |
| 5 | TRUMP/USD | 71.046 | 0.8127 | +1.29% | 2.95x |
| 6 | INJ/USD | 69.796 | 6.193 | +2.32% | 1.75x |
| 7 | XAUT/USD | 64.178 | 3734.6 | -0.03% | 0.26x |
| 8 | SHX/USD | 61.043 | 0.00336 | +0.54% | 0.75x |
| 9 | HYPE/USD | 57.585 | 64.64 | +3.00% | 0.57x |
| 10 | TRIA/USD | 56.710 | 0.00261 | +2.81% | 2.11x |
| 11 | XPL/USD | 42.611 | 0.04609 | +1.75% | 15.55x |
| 12 | BAT/USD | 31.991 | 0.07117 | +1.50% | 2.52x |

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

- Persisted scans: 2904; predictions: 26536; observations: 1761497.
- Matured sampled outcomes across 1/6/24/48h: 73289; gap abstentions: 28239. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47193811938 · **Generation:** 2904 · **Legacy run:** 47193811938
**Main quote time:** 2026-12-03T20:18:48.070314+00:00 · **Legacy report time:** 2026-12-03T20:19:32.048774+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3181 | 120.98 | +3.11% | 2.51x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05064 | 100.95 | +0.90% | 1.08x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8127 | 92.48 | +1.29% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD ⭐ | 6.193 | 88.83 | +2.32% | 1.75x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | PAXG/USD | 3738.26 | 84.85 | -0.11% | 2.03x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | TRIA/USD ⭐ | 0.00261 | 81.81 | +2.81% | 2.11x | STRONG 91/100 | VERY_HIGH 79/100 | Watch |
| 7 | PEARL/USD | 1.5421 | 77.96 | -0.70% | 0.55x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 64.64 | 68.31 | +3.00% | 0.57x | MODERATE 64/100 | VERY_HIGH 80/100 | Watch |
| 9 | XPL/USD ⭐ | 0.04609 | 66.35 | +1.75% | 15.55x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 10 | SHX/USD | 0.00336 | 61.20 | +0.54% | 0.75x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 11 | XAUT/USD | 3734.6 | 56.62 | -0.03% | 0.26x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BAT/USD | 0.07117 | 54.50 | +1.50% | 2.52x | STRONG 82/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3104 | 99.03 | +3.11% | 2.51x | 65794 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05067 | 94.06 | +0.90% | 1.08x | 22106 | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.813 | 88.40 | +1.29% | 2.95x | 7312 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | TRIA/USD ⭐ | 0.002612 | 82.96 | +2.81% | 2.11x | 3045 | STRONG 91/100 | EXTREME 89/100 | Do nothing |
| 5 | INJ/USD ⭐ | 6.186 | 79.20 | +2.32% | 1.75x | 15074 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | XPL/USD ⭐ | 0.046 | 52.06 | +1.75% | 15.55x | 6022 | STRONG 86/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, NIGHT/USD, TRUMP/USD, INJ/USD, TRIA/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

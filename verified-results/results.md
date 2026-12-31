# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T05:00:32.536923+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52904642115
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 345f9c2e258f2b4b34c9ee435db5c28e8952c4a2 (atomic ledger/results publication)
**Ledger generation:** 6018 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1035.3 | 128.700 | 94.597 | +6.36% | +3.82% | 14.35x | 9.9 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003703 | 116.569 | 92.927 | +6.35% | +1.73% | 28.87x | 8.1 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PENGU/USD | 0.003798 | 99.104 | 88.802 | +6.93% | -0.94% | 2.61x | 5.3 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.88 | 97.823 | 93.532 | +5.61% | +0.69% | 1.08x | 1.4 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.1064 | 93.679 | 97.181 | +9.32% | -0.23% | 0.76x | 5.6 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1645.69 | 92.796 | 76.960 | +3.21% | +0.17% | 2.59x | 1.0 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DASH/USD | 36.251 | 90.981 | 90.853 | +5.95% | +1.08% | 0.47x | 11.6 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.12175 | 89.692 | 75.061 | +3.51% | -0.07% | 4.25x | 9.0 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | STRK/USD | 0.08213 | 84.030 | 90.874 | +11.60% | +0.10% | 0.27x | 18.3 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5746 | 72.200 | 77.457 | +3.46% | +0.30% | 0.33x | 3.5 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 51263.2 | 71.625 | 73.429 | +2.63% | +0.26% | 0.69x | 0.0 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.048196 | 70.797 | 72.150 | +2.48% | +0.26% | 0.73x | 0.4 | 2026-12-31T05:00:24.053734+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.181 | 0.1064 | -0.23% | 0.76x |
| 2 | ZEC/USD | 94.597 | 1035.3 | +3.82% | 14.35x |
| 3 | HYPE/USD | 93.532 | 69.88 | +0.69% | 1.08x |
| 4 | PUMP/USD | 92.927 | 0.003703 | +1.73% | 28.87x |
| 5 | STRK/USD | 90.874 | 0.08213 | +0.10% | 0.27x |
| 6 | DASH/USD | 90.853 | 36.251 | +1.08% | 0.47x |
| 7 | PENGU/USD | 88.802 | 0.003798 | -0.94% | 2.61x |
| 8 | SUI/USD | 77.457 | 0.5746 | +0.30% | 0.33x |
| 9 | ETH/USD | 76.960 | 1645.69 | +0.17% | 2.59x |
| 10 | ALGO/USD | 75.061 | 0.12175 | -0.07% | 4.25x |
| 11 | XBT/USD | 73.429 | 51263.2 | +0.26% | 0.69x |
| 12 | XDG/USD | 72.150 | 0.048196 | +0.26% | 0.73x |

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

- Persisted scans: 6018; predictions: 58236; observations: 3634423.
- Matured sampled outcomes across 1/6/24/48h: 178503; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1194 (sampled only; not a success-rate estimate).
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

**Writer:** 52904642115 · **Generation:** 6018 · **Legacy run:** 52904642115
**Main quote time:** 2026-12-31T05:00:32.536923+00:00 · **Legacy report time:** 2026-12-31T05:01:07.210803+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1035.3 | 128.70 | +3.82% | 14.35x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003703 | 116.57 | +1.73% | 28.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PENGU/USD | 0.003798 | 99.10 | -0.94% | 2.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.88 | 97.82 | +0.69% | 1.08x | STRONG 94/100 | HIGH 62/100 | Watch |
| 5 | CC/USD | 0.1064 | 93.68 | -0.23% | 0.76x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD ⭐ | 1645.69 | 92.80 | +0.17% | 2.59x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | DASH/USD | 36.251 | 90.98 | +1.08% | 0.47x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 8 | ALGO/USD | 0.12175 | 89.69 | -0.07% | 4.25x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | STRK/USD | 0.08213 | 84.03 | +0.10% | 0.27x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.5746 | 72.20 | +0.30% | 0.33x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 51263.2 | 71.62 | +0.26% | 0.69x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.048196 | 70.80 | +0.26% | 0.73x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1033.93 | 100.00 | +3.82% | 14.35x | 54081 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.91 | 99.55 | +0.69% | 1.08x | 16840 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003703 | 96.72 | +1.73% | 28.87x | 7368 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1645.73 | 94.69 | +0.17% | 2.59x | 50721 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PUMP/USD, HYPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

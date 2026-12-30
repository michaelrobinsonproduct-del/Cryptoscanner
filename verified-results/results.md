# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T20:05:50.885782+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52828844232
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 52eb5efcf80f8af2b2199d28eceedf5ed8767e0b (atomic ledger/results publication)
**Ledger generation:** 5978 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 947.61 | 115.423 | 98.047 | +9.57% | +0.48% | 5.33x | 3.9 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5254 | 110.274 | 96.433 | +10.79% | +0.78% | 1.99x | 7.1 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09518 | 104.962 | 97.708 | +6.25% | -0.78% | 2.12x | 2.1 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 4.7488 | 102.581 | 90.293 | +5.22% | +0.45% | 2.01x | 2.5 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04221 | 89.445 | 76.645 | +3.43% | +0.12% | 2.22x | 4.7 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 48344.6 | 75.088 | 59.677 | +0.67% | +0.08% | 2.56x | 0.0 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1558.67 | 59.812 | 65.211 | +1.46% | +0.14% | 0.39x | 0.1 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.1163 | 58.726 | 66.219 | +2.34% | +0.09% | 0.21x | 10.3 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | OP/USD | 0.06375 | 50.629 | 59.987 | +4.23% | -0.28% | 0.20x | 4.7 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5237 | 35.606 | 41.820 | +1.04% | +0.33% | 0.22x | 3.8 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.511 | 28.000 | 34.678 | +0.31% | +0.24% | 0.21x | 1.8 | 2026-12-30T20:05:41.909176+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.047 | 947.61 | +0.48% | 5.33x |
| 2 | CC/USD | 97.708 | 0.09518 | -0.78% | 2.12x |
| 3 | NEAR/USD | 96.433 | 2.5254 | +0.78% | 1.99x |
| 4 | UNI/USD | 90.293 | 4.7488 | +0.45% | 2.01x |
| 5 | NIGHT/USD | 76.645 | 0.04221 | +0.12% | 2.22x |
| 6 | ALGO/USD | 66.219 | 0.1163 | +0.09% | 0.21x |
| 7 | ETH/USD | 65.211 | 1558.67 | +0.14% | 0.39x |
| 8 | OP/USD | 59.987 | 0.06375 | -0.28% | 0.20x |
| 9 | XBT/USD | 59.677 | 48344.6 | +0.08% | 2.56x |
| 10 | DOT/USD | 41.820 | 0.5237 | +0.33% | 0.22x |
| 11 | AVAX/USD | 34.678 | 5.511 | +0.24% | 0.21x |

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

- Persisted scans: 5978; predictions: 57765; observations: 3610208.
- Matured sampled outcomes across 1/6/24/48h: 176434; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1176 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52828844232 · **Generation:** 5978 · **Legacy run:** 52828844232
**Main quote time:** 2026-12-30T20:05:50.885782+00:00 · **Legacy report time:** 2026-12-30T20:06:38.516161+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.61 | 115.42 | +0.48% | 5.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5254 | 110.27 | +0.78% | 1.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09518 | 104.96 | -0.78% | 2.12x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD ⭐ | 4.7488 | 102.58 | +0.45% | 2.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.04221 | 89.44 | +0.12% | 2.22x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 48344.6 | 75.09 | +0.08% | 2.56x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1558.67 | 59.81 | +0.14% | 0.39x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.1163 | 58.73 | +0.09% | 0.21x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | OP/USD | 0.06375 | 50.63 | -0.28% | 0.20x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | DOT/USD | 0.5237 | 35.61 | +0.33% | 0.22x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 11 | AVAX/USD | 5.511 | 28.00 | +0.24% | 0.21x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 946.99 | 100.00 | +0.48% | 5.33x | 46916 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.7443 | 99.46 | +0.45% | 2.01x | 7396 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.5168 | 91.32 | +0.78% | 1.99x | 29183 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04218 | 88.04 | +0.12% | 2.22x | 30747 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, NEAR/USD, UNI/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

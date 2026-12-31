# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T20:07:22.263086+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53029530046
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b7b350db739c71dab810313859bd06ee97f95df (atomic ledger/results publication)
**Ledger generation:** 6082 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.7 | 105.341 | 98.584 | +6.85% | +0.27% | 1.54x | 2.8 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1028.35 | 84.970 | 93.169 | +5.65% | -0.23% | 0.29x | 2.7 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07474 | 78.305 | 61.922 | +1.56% | +1.04% | 2.12x | 8.0 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.003641 | 69.419 | 77.880 | +4.57% | +0.08% | 0.11x | 11.0 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.09841 | 58.597 | 61.752 | +1.11% | -1.85% | 1.61x | 2.0 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | MODERATE 49/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3553.49 | 48.150 | 49.695 | +1.33% | +0.04% | 0.83x | 1.6 | 2026-12-31T20:07:15.832255+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.584 | 70.7 | +0.27% | 1.54x |
| 2 | ZEC/USD | 93.169 | 1028.35 | -0.23% | 0.29x |
| 3 | PUMP/USD | 77.880 | 0.003641 | +0.08% | 0.11x |
| 4 | STRK/USD | 61.922 | 0.07474 | +1.04% | 2.12x |
| 5 | CC/USD | 61.752 | 0.09841 | -1.85% | 1.61x |
| 6 | PAXG/USD | 49.695 | 3553.49 | +0.04% | 0.83x |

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

- Persisted scans: 6082; predictions: 58971; observations: 3673156.
- Matured sampled outcomes across 1/6/24/48h: 182057; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1302 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53029530046 · **Generation:** 6082 · **Legacy run:** 53029530046
**Main quote time:** 2026-12-31T20:07:22.263086+00:00 · **Legacy report time:** 2026-12-31T20:08:14.154871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.7 | 105.34 | +0.27% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 1028.35 | 84.97 | -0.23% | 0.29x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD ⭐ | 0.07474 | 78.31 | +1.04% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD | 0.003641 | 69.42 | +0.08% | 0.11x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.09841 | 58.60 | -1.85% | 1.61x | MODERATE 49/100 | HIGH 65/100 | Do nothing |
| 6 | PAXG/USD | 3553.49 | 48.15 | +0.04% | 0.83x | WEAK 44/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.59 | 94.47 | +0.27% | 1.54x | 18649 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07477 | 65.48 | +1.04% | 2.12x | 19932 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T16:49:30.653211+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46285706781
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2c74fb73c0dcf30e1cfaa4379e5dfac45b6d6387 (atomic ledger/results publication)
**Ledger generation:** 2327 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05465 | 93.349 | 79.624 | +3.78% | -0.26% | 2.61x | 3.7 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.512e-06 | 80.753 | 71.572 | +4.03% | +0.40% | 1.72x | 5.7 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 65.32 | 80.352 | 82.487 | +4.15% | -0.21% | 0.89x | 3.1 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 72.07 | 76.318 | 70.098 | +2.26% | -0.11% | 1.68x | 1.4 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | OP/USD | 0.0714 | 76.176 | 60.473 | +4.69% | +0.14% | 2.82x | 14.0 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.00264 | 72.819 | 60.083 | +3.98% | -0.45% | 4.89x | 3.8 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0580139 | 67.769 | 63.772 | +2.31% | +0.04% | 1.38x | 0.4 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1660.15 | 66.538 | 60.962 | +0.86% | -0.09% | 1.60x | 0.1 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 59953 | 63.708 | 62.423 | +1.06% | -0.10% | 1.18x | 0.0 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ZEC/USD | 735.03 | 57.969 | 68.404 | +2.20% | -0.76% | 0.33x | 3.9 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.94596 | 53.930 | 59.684 | +0.71% | -0.14% | 0.49x | 0.6 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BCH/USD | 212 | 52.264 | 43.836 | +0.27% | -0.15% | 1.92x | 0.5 | 2026-11-29T16:49:22.454908+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.487 | 65.32 | -0.21% | 0.89x |
| 2 | NIGHT/USD | 79.624 | 0.05465 | -0.26% | 2.61x |
| 3 | PEPE/USD | 71.572 | 3.512e-06 | +0.40% | 1.72x |
| 4 | SOL/USD | 70.098 | 72.07 | -0.11% | 1.68x |
| 5 | ZEC/USD | 68.404 | 735.03 | -0.76% | 0.33x |
| 6 | XDG/USD | 63.772 | 0.0580139 | +0.04% | 1.38x |
| 7 | XBT/USD | 62.423 | 59953 | -0.10% | 1.18x |
| 8 | ETH/USD | 60.962 | 1660.15 | -0.09% | 1.60x |
| 9 | OP/USD | 60.473 | 0.0714 | +0.14% | 2.82x |
| 10 | PUMP/USD | 60.083 | 0.00264 | -0.45% | 4.89x |
| 11 | XRP/USD | 59.684 | 0.94596 | -0.14% | 0.49x |
| 12 | BCH/USD | 43.836 | 212 | -0.15% | 1.92x |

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

- Persisted scans: 2327; predictions: 20337; observations: 1409557.
- Matured sampled outcomes across 1/6/24/48h: 51574; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46285706781 · **Generation:** 2327 · **Legacy run:** 46285706781
**Main quote time:** 2026-11-29T16:49:30.653211+00:00 · **Legacy report time:** 2026-11-29T16:50:32.508656+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05465 | 93.35 | -0.26% | 2.61x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.512e-06 | 80.75 | +0.40% | 1.72x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 65.32 | 80.35 | -0.21% | 0.89x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD | 72.07 | 76.32 | -0.11% | 1.68x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | OP/USD ⭐ | 0.0714 | 76.18 | +0.14% | 2.82x | STRONG 88/100 | HIGH 66/100 | Watch |
| 6 | PUMP/USD | 0.00264 | 72.82 | -0.45% | 4.89x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0580139 | 67.77 | +0.04% | 1.38x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1660.15 | 66.54 | -0.09% | 1.60x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 59953 | 63.71 | -0.10% | 1.18x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | ZEC/USD | 735.03 | 57.97 | -0.76% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.94596 | 53.93 | -0.14% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BCH/USD | 212 | 52.26 | -0.15% | 1.92x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.512e-06 | 97.90 | +0.29% | 3.45x | 6313 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | OP/USD ⭐ | 0.0714 | 81.62 | +0.28% | 5.11x | 3197 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.058053 | 75.36 | +0.36% | 1.04x | 6520 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PEPE/USD, OP/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

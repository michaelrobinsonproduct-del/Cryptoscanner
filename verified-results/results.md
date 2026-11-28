# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:52:51.487339+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46193537117
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5244fb044ce6915431fc2ddd122788ba62e794f1 (atomic ledger/results publication)
**Ledger generation:** 2211 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.025025 | 88.632 | 67.891 | +5.53% | +1.15% | 4.38x | 4.4 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 423.84 | 78.575 | 73.433 | +4.07% | +0.44% | 1.29x | 20.1 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0521 | 76.668 | 76.626 | +3.70% | +0.10% | 0.96x | 3.8 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 4 | VVV/USD | 26.129 | 46.452 | 45.805 | +1.48% | -0.11% | 1.12x | 9.6 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07487 | 42.345 | 39.661 | +0.97% | +0.51% | 1.01x | 4.0 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 6 | BCH/USD | 210.85 | 40.002 | 46.769 | +1.86% | +0.51% | 0.07x | 3.3 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TEL/USD | 0.002319 | 39.258 | 54.855 | +10.43% | -1.82% | 0.35x | 43.1 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | WEAK 10/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00111442 | 16.356 | 32.869 | +2.57% | -2.68% | 0.69x | 38.7 | 2026-11-28T21:52:48.159431+00:00 | Not calibrated | WEAK 0/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 76.626 | 0.0521 | +0.10% | 0.96x |
| 2 | XMR/USD | 73.433 | 423.84 | +0.44% | 1.29x |
| 3 | SENT/USD | 67.891 | 0.025025 | +1.15% | 4.38x |
| 4 | TEL/USD | 54.855 | 0.002319 | -1.82% | 0.35x |
| 5 | BCH/USD | 46.769 | 210.85 | +0.51% | 0.07x |
| 6 | VVV/USD | 45.805 | 26.129 | -0.11% | 1.12x |
| 7 | CC/USD | 39.661 | 0.07487 | +0.51% | 1.01x |
| 8 | AKE/USD | 32.869 | 0.00111442 | -2.68% | 0.69x |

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

- Persisted scans: 2211; predictions: 19510; observations: 1338956.
- Matured sampled outcomes across 1/6/24/48h: 47848; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46193537117 · **Generation:** 2211 · **Legacy run:** 46193537117
**Main quote time:** 2026-11-28T21:52:51.487339+00:00 · **Legacy report time:** 2026-11-28T21:53:33.635011+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025025 | 88.63 | +1.15% | 4.38x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 423.84 | 78.58 | +0.44% | 1.29x | STRONG 74/100 | HIGH 67/100 | Watch |
| 3 | NIGHT/USD | 0.0521 | 76.67 | +0.10% | 0.96x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD | 26.129 | 46.45 | -0.11% | 1.12x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | CC/USD ⭐ | 0.07487 | 42.34 | +0.51% | 1.01x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 6 | BCH/USD | 210.85 | 40.00 | +0.51% | 0.07x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 7 | TEL/USD | 0.002319 | 39.26 | -1.82% | 0.35x | WEAK 10/100 | EXTREME 100/100 | Do nothing |
| 8 | AKE/USD | 0.00111442 | 16.36 | -2.68% | 0.69x | WEAK 0/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 423.02 | 96.65 | +0.44% | 1.29x | 16386 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025025 | 93.28 | +1.15% | 4.38x | 6470 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.07487 | 42.47 | +0.51% | 1.01x | 5249 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SENT/USD, XMR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

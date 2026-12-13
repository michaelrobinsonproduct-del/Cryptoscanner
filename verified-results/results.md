# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T21:45:45.725531+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49167418403
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d9229774c6e71f8de9a542aa167608fc3b03e518 (atomic ledger/results publication)
**Ledger generation:** 4043 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.57 | 92.011 | 81.106 | +3.85% | +0.16% | 2.01x | 1.6 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | KAS/USD | 0.02411 | 86.831 | 70.583 | +8.21% | +0.25% | 2.66x | 20.8 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02775 | 79.626 | 66.875 | +8.65% | +2.66% | 0.94x | 21.6 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ZEC/USD | 726.7 | 72.609 | 66.841 | +1.78% | -0.13% | 1.64x | 1.2 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78936 | 69.664 | 65.400 | +1.57% | -0.00% | 1.43x | 1.1 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 57.74 | 62.560 | 62.104 | +1.14% | -0.05% | 1.07x | 1.7 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0479582 | 58.810 | 43.821 | +0.84% | -0.00% | 3.23x | 1.9 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5065 | 58.103 | 62.230 | +1.35% | -0.15% | 0.66x | 4.4 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.27606 | 57.888 | 42.796 | +1.22% | +0.02% | 3.39x | 1.4 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ETH/USD | 1476.64 | 56.989 | 64.154 | +1.31% | +0.01% | 0.28x | 0.1 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 47862.2 | 54.450 | 58.806 | +0.55% | -0.06% | 0.59x | 0.0 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5582 | 53.558 | 57.153 | +3.74% | +0.34% | 0.47x | 1.8 | 2026-12-13T21:45:38.541092+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.106 | 61.57 | +0.16% | 2.01x |
| 2 | KAS/USD | 70.583 | 0.02411 | +0.25% | 2.66x |
| 3 | XPL/USD | 66.875 | 0.02775 | +2.66% | 0.94x |
| 4 | ZEC/USD | 66.841 | 726.7 | -0.13% | 1.64x |
| 5 | XRP/USD | 65.400 | 0.78936 | -0.00% | 1.43x |
| 6 | ETH/USD | 64.154 | 1476.64 | +0.01% | 0.28x |
| 7 | NEAR/USD | 62.230 | 2.5065 | -0.15% | 0.66x |
| 8 | SOL/USD | 62.104 | 57.74 | -0.05% | 1.07x |
| 9 | XBT/USD | 58.806 | 47862.2 | -0.06% | 0.59x |
| 10 | DOT/USD | 57.153 | 0.5582 | +0.34% | 0.47x |
| 11 | XDG/USD | 43.821 | 0.0479582 | -0.00% | 3.23x |
| 12 | TRX/USD | 42.796 | 0.27606 | +0.02% | 3.39x |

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

- Persisted scans: 4043; predictions: 38744; observations: 2446242.
- Matured sampled outcomes across 1/6/24/48h: 114175; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 971 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49167418403 · **Generation:** 4043 · **Legacy run:** 49167418403
**Main quote time:** 2026-12-13T21:45:45.725531+00:00 · **Legacy report time:** 2026-12-13T21:46:32.007043+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.57 | 92.01 | +0.16% | 2.01x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02411 | 86.83 | +0.25% | 2.66x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | XPL/USD | 0.02775 | 79.63 | +2.66% | 0.94x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 4 | ZEC/USD | 726.7 | 72.61 | -0.13% | 1.64x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78936 | 69.66 | -0.00% | 1.43x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 57.74 | 62.56 | -0.05% | 1.07x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0479582 | 58.81 | -0.00% | 3.23x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.5065 | 58.10 | -0.15% | 0.66x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.27606 | 57.89 | +0.02% | 3.39x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | ETH/USD | 1476.64 | 56.99 | +0.01% | 0.28x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 47862.2 | 54.45 | -0.06% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DOT/USD | 0.5582 | 53.56 | +0.34% | 0.47x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.48 | 97.59 | +0.16% | 2.01x | 8704 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02404 | 80.98 | +0.25% | 2.66x | 3680 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

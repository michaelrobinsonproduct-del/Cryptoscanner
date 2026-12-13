# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T05:01:01.105811+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49068948267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 43d2e35f5ae179be06e5cea1ec667b2645e62d0d (atomic ledger/results publication)
**Ledger generation:** 3972 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TNSR/USD | 0.01784 | 91.507 | 65.395 | +11.71% | +2.22% | 2.96x | 22.3 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.12 | 88.992 | 72.677 | +3.09% | +0.26% | 7.42x | 3.3 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1478.41 | 80.367 | 65.004 | +1.43% | +0.07% | 3.06x | 0.1 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78555 | 76.482 | 61.775 | +1.08% | -0.06% | 8.00x | 1.5 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 40.11 | 71.752 | 57.251 | +0.68% | -0.10% | 4.57x | 5.0 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 57.98 | 68.117 | 65.050 | +1.56% | +0.03% | 1.29x | 1.7 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 48250 | 66.430 | 64.508 | +1.36% | +0.19% | 1.09x | 0.0 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9563 | 66.250 | 66.950 | +4.48% | -0.35% | 1.11x | 6.8 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.03335 | 65.526 | 57.182 | +6.99% | -1.33% | 6.28x | 42.1 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | ZEC/USD | 723.5 | 58.411 | 60.248 | +1.33% | +0.30% | 0.67x | 8.2 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 149.2892 | 47.203 | 49.674 | +1.03% | -0.02% | 0.76x | 3.5 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.03866 | 43.190 | 39.375 | +0.29% | -0.03% | 1.39x | 2.6 | 2026-12-13T05:00:54.386735+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 72.677 | 61.12 | +0.26% | 7.42x |
| 2 | UNI/USD | 66.950 | 3.9563 | -0.35% | 1.11x |
| 3 | TNSR/USD | 65.395 | 0.01784 | +2.22% | 2.96x |
| 4 | SOL/USD | 65.050 | 57.98 | +0.03% | 1.29x |
| 5 | ETH/USD | 65.004 | 1478.41 | +0.07% | 3.06x |
| 6 | XBT/USD | 64.508 | 48250 | +0.19% | 1.09x |
| 7 | XRP/USD | 61.775 | 0.78555 | -0.06% | 8.00x |
| 8 | ZEC/USD | 60.248 | 723.5 | +0.30% | 0.67x |
| 9 | LTC/USD | 57.251 | 40.11 | -0.10% | 4.57x |
| 10 | FIGHT/USD | 57.182 | 0.03335 | -1.33% | 6.28x |
| 11 | TAO/USD | 49.674 | 149.2892 | -0.02% | 0.76x |
| 12 | NIGHT/USD | 39.375 | 0.03866 | -0.03% | 1.39x |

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

- Persisted scans: 3972; predictions: 37892; observations: 2403500.
- Matured sampled outcomes across 1/6/24/48h: 110707; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 898 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49068948267 · **Generation:** 3972 · **Legacy run:** 49068948267
**Main quote time:** 2026-12-13T05:01:01.105811+00:00 · **Legacy report time:** 2026-12-13T05:01:54.970368+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TNSR/USD ⭐ | 0.01784 | 91.51 | +2.22% | 2.96x | STRONG 100/100 | VERY_HIGH 79/100 | Watch |
| 2 | HYPE/USD ⭐ | 61.12 | 88.99 | +0.26% | 7.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1478.41 | 80.37 | +0.07% | 3.06x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD | 0.78555 | 76.48 | -0.06% | 8.00x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 40.11 | 71.75 | -0.10% | 4.57x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 57.98 | 68.12 | +0.03% | 1.29x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 48250 | 66.43 | +0.19% | 1.09x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.9563 | 66.25 | -0.35% | 1.11x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | FIGHT/USD | 0.03335 | 65.53 | -1.33% | 6.28x | MODERATE 48/100 | EXTREME 92/100 | Do nothing |
| 10 | ZEC/USD | 723.5 | 58.41 | +0.30% | 0.67x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 149.2892 | 47.20 | -0.02% | 0.76x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 12 | NIGHT/USD | 0.03866 | 43.19 | -0.03% | 1.39x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.1 | 92.93 | +0.26% | 7.42x | 6706 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TNSR/USD ⭐ | 0.01768 | 85.43 | +2.22% | 2.96x | 6254 | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 3 | ETH/USD ⭐ | 1487.77 | 75.98 | +0.07% | 3.06x | 26008 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 48455.6 | 70.96 | +0.19% | 1.09x | 108011 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TNSR/USD, HYPE/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

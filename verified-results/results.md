# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:34:15.780511+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46366696763
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0824fb4bbfd566df5e6980187b5d012235bd7a37 (atomic ledger/results publication)
**Ledger generation:** 2409 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.07 | 83.549 | 66.153 | +1.81% | +0.48% | 2.83x | 3.0 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1671.64 | 74.674 | 62.205 | +1.03% | +0.00% | 2.25x | 0.1 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 763.19 | 63.627 | 64.096 | +1.70% | +0.55% | 0.68x | 5.6 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.0078 | 58.662 | 66.060 | +1.82% | +0.47% | 0.03x | 3.3 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SENT/USD | 0.024348 | 56.447 | 42.328 | +2.06% | -0.18% | 3.40x | 6.2 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XRP/USD | 0.94521 | 55.505 | 60.516 | +0.80% | +0.19% | 0.40x | 0.1 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 71.93 | 54.332 | 60.292 | +0.86% | +0.21% | 0.30x | 1.4 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6585 | 53.256 | 56.577 | +0.44% | +0.12% | 0.61x | 3.0 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0576741 | 52.748 | 56.590 | +0.41% | +0.15% | 0.54x | 0.3 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.535e-06 | 50.367 | 56.421 | +1.84% | -0.28% | 0.54x | 2.8 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 6.431 | 37.956 | 44.291 | +0.70% | +0.02% | 0.36x | 4.7 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 555.98 | 28.744 | 35.830 | +0.29% | +0.12% | 0.23x | 2.7 | 2026-11-30T06:34:09.867966+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 66.153 | 67.07 | +0.48% | 2.83x |
| 2 | NEAR/USD | 66.060 | 3.0078 | +0.47% | 0.03x |
| 3 | ZEC/USD | 64.096 | 763.19 | +0.55% | 0.68x |
| 4 | ETH/USD | 62.205 | 1671.64 | +0.00% | 2.25x |
| 5 | XRP/USD | 60.516 | 0.94521 | +0.19% | 0.40x |
| 6 | SOL/USD | 60.292 | 71.93 | +0.21% | 0.30x |
| 7 | XDG/USD | 56.590 | 0.0576741 | +0.15% | 0.54x |
| 8 | SUI/USD | 56.577 | 0.6585 | +0.12% | 0.61x |
| 9 | PEPE/USD | 56.421 | 3.535e-06 | -0.28% | 0.54x |
| 10 | AVAX/USD | 44.291 | 6.431 | +0.02% | 0.36x |
| 11 | SENT/USD | 42.328 | 0.024348 | -0.18% | 3.40x |
| 12 | BNB/USD | 35.830 | 555.98 | +0.12% | 0.23x |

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

- Persisted scans: 2409; predictions: 21255; observations: 1459495.
- Matured sampled outcomes across 1/6/24/48h: 54761; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46366696763 · **Generation:** 2409 · **Legacy run:** 46366696763
**Main quote time:** 2026-11-30T06:34:15.780511+00:00 · **Legacy report time:** 2026-11-30T06:35:01.148066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.07 | 83.55 | +0.48% | 2.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1671.64 | 74.67 | +0.00% | 2.25x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 763.19 | 63.63 | +0.55% | 0.68x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD | 3.0078 | 58.66 | +0.47% | 0.03x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | SENT/USD ⭐ | 0.024348 | 56.45 | -0.18% | 3.40x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 6 | XRP/USD | 0.94521 | 55.51 | +0.19% | 0.40x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 71.93 | 54.33 | +0.21% | 0.30x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.6585 | 53.26 | +0.12% | 0.61x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0576741 | 52.75 | +0.15% | 0.54x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.535e-06 | 50.37 | -0.28% | 0.54x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AVAX/USD | 6.431 | 37.96 | +0.02% | 0.36x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 555.98 | 28.74 | +0.12% | 0.23x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.99 | 77.98 | +0.48% | 2.83x | 23151 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.024359 | 60.55 | +0.80% | 1.66x | 4929 | STRONG 85/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

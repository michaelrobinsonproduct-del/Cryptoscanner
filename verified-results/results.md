# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T05:53:29.053854+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47759145793
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 68614d42533af91d2b0b12f233edced20c121ac4 (atomic ledger/results publication)
**Ledger generation:** 3349 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1481.83 | 75.324 | 79.004 | +3.57% | -0.41% | 0.84x | 2.0 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 2 | VVV/USD | 24.364 | 72.929 | 68.550 | +3.83% | -0.33% | 1.60x | 11.1 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0495416 | 71.158 | 59.624 | +1.11% | -0.69% | 2.64x | 6.3 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SHX/USD | 0.003141 | 69.037 | 61.004 | +4.70% | +0.00% | 1.80x | 6.4 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78001 | 68.541 | 63.941 | +1.41% | -0.51% | 1.71x | 1.8 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47607.9 | 67.270 | 73.432 | +2.63% | -0.16% | 0.47x | 0.0 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.572e-06 | 61.930 | 64.767 | +1.80% | -0.55% | 0.99x | 5.6 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ADA/USD | 0.12939 | 61.558 | 54.084 | +0.39% | -0.59% | 2.04x | 7.3 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TAO/USD | 155.7136 | 58.278 | 53.394 | +0.35% | -0.59% | 1.78x | 8.1 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRX/USD | 0.264768 | 56.003 | 53.508 | +0.36% | -0.13% | 1.32x | 1.5 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0538 | 54.986 | 51.730 | +1.23% | -0.55% | 1.60x | 5.4 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 459.38 | 51.345 | 42.388 | +0.28% | -0.55% | 2.17x | 3.5 | 2026-12-07T05:53:20.773821+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 79.004 | 1481.83 | -0.41% | 0.84x |
| 2 | XBT/USD | 73.432 | 47607.9 | -0.16% | 0.47x |
| 3 | VVV/USD | 68.550 | 24.364 | -0.33% | 1.60x |
| 4 | PEPE/USD | 64.767 | 3.572e-06 | -0.55% | 0.99x |
| 5 | XRP/USD | 63.941 | 0.78001 | -0.51% | 1.71x |
| 6 | SHX/USD | 61.004 | 0.003141 | +0.00% | 1.80x |
| 7 | XDG/USD | 59.624 | 0.0495416 | -0.69% | 2.64x |
| 8 | ADA/USD | 54.084 | 0.12939 | -0.59% | 2.04x |
| 9 | TRX/USD | 53.508 | 0.264768 | -0.13% | 1.32x |
| 10 | TAO/USD | 53.394 | 155.7136 | -0.59% | 1.78x |
| 11 | UNI/USD | 51.730 | 4.0538 | -0.55% | 1.60x |
| 12 | BNB/USD | 42.388 | 459.38 | -0.55% | 2.17x |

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

- Persisted scans: 3349; predictions: 31112; observations: 2031256.
- Matured sampled outcomes across 1/6/24/48h: 87966; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47759145793 · **Generation:** 3349 · **Legacy run:** 47759145793
**Main quote time:** 2026-12-07T05:53:29.053854+00:00 · **Legacy report time:** 2026-12-07T05:53:59.002327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1481.83 | 75.32 | -0.41% | 0.84x | WEAK 43/100 | HIGH 68/100 | Watch |
| 2 | VVV/USD | 24.364 | 72.93 | -0.33% | 1.60x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 3 | XDG/USD | 0.0495416 | 71.16 | -0.69% | 2.64x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | SHX/USD | 0.003141 | 69.04 | +0.00% | 1.80x | STRONG 70/100 | HIGH 67/100 | Watch |
| 5 | XRP/USD | 0.78001 | 68.54 | -0.51% | 1.71x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47607.9 | 67.27 | -0.16% | 0.47x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | PEPE/USD | 3.572e-06 | 61.93 | -0.55% | 0.99x | WEAK 36/100 | HIGH 68/100 | Watch |
| 8 | ADA/USD | 0.12939 | 61.56 | -0.59% | 2.04x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | TAO/USD | 155.7136 | 58.28 | -0.59% | 1.78x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 10 | TRX/USD | 0.264768 | 56.00 | -0.13% | 1.32x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 4.0538 | 54.99 | -0.55% | 1.60x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 459.38 | 51.35 | -0.55% | 2.17x | MODERATE 56/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

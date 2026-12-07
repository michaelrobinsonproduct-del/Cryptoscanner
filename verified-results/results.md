# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:23:06.948113+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47748470939
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 29b3a2adebc797e4fb564b53aa1992a876ee7902 (atomic ledger/results publication)
**Ledger generation:** 3340 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 35.1 | 76.058 | 62.053 | +1.21% | -0.20% | 4.59x | 2.8 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LINK/USD | 7.62 | 74.322 | 59.772 | +0.99% | -0.09% | 2.57x | 4.4 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1469.53 | 74.316 | 72.978 | +2.71% | +0.20% | 1.03x | 2.0 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | QNT/USD | 121.96 | 71.010 | 60.206 | +1.62% | -0.84% | 3.25x | 5.8 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRX/USD | 0.264575 | 68.732 | 52.315 | +0.29% | +0.28% | 4.52x | 2.1 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.41 | 66.216 | 57.162 | +0.43% | -0.07% | 1.94x | 1.6 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 304.35 | 63.354 | 65.752 | +2.05% | -0.52% | 1.02x | 7.2 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 47175.5 | 63.184 | 66.907 | +1.70% | +0.06% | 0.60x | 0.0 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77592 | 62.842 | 60.471 | +0.87% | -0.16% | 1.32x | 1.3 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SUI/USD | 0.59 | 60.977 | 57.363 | +0.58% | -0.08% | 1.40x | 3.4 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0493985 | 54.954 | 60.424 | +0.82% | -0.14% | 0.52x | 0.6 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.04619 | 43.041 | 55.372 | +1.78% | -0.73% | 0.13x | 4.3 | 2026-12-07T04:23:00.437432+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 72.978 | 1469.53 | +0.20% | 1.03x |
| 2 | XBT/USD | 66.907 | 47175.5 | +0.06% | 0.60x |
| 3 | XMR/USD | 65.752 | 304.35 | -0.52% | 1.02x |
| 4 | LTC/USD | 62.053 | 35.1 | -0.20% | 4.59x |
| 5 | XRP/USD | 60.471 | 0.77592 | -0.16% | 1.32x |
| 6 | XDG/USD | 60.424 | 0.0493985 | -0.14% | 0.52x |
| 7 | QNT/USD | 60.206 | 121.96 | -0.84% | 3.25x |
| 8 | LINK/USD | 59.772 | 7.62 | -0.09% | 2.57x |
| 9 | SUI/USD | 57.363 | 0.59 | -0.08% | 1.40x |
| 10 | SOL/USD | 57.162 | 61.41 | -0.07% | 1.94x |
| 11 | NIGHT/USD | 55.372 | 0.04619 | -0.73% | 0.13x |
| 12 | TRX/USD | 52.315 | 0.264575 | +0.28% | 4.52x |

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

- Persisted scans: 3340; predictions: 31004; observations: 2025784.
- Matured sampled outcomes across 1/6/24/48h: 87570; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47748470939 · **Generation:** 3340 · **Legacy run:** 47748470939
**Main quote time:** 2026-12-07T04:23:06.948113+00:00 · **Legacy report time:** 2026-12-07T04:23:45.556052+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 35.1 | 76.06 | -0.20% | 4.59x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | LINK/USD | 7.62 | 74.32 | -0.09% | 2.57x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD ⭐ | 1469.53 | 74.32 | +0.20% | 1.03x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | QNT/USD | 121.96 | 71.01 | -0.84% | 3.25x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | TRX/USD | 0.264575 | 68.73 | +0.28% | 4.52x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 61.41 | 66.22 | -0.07% | 1.94x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 304.35 | 63.35 | -0.52% | 1.02x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 47175.5 | 63.18 | +0.06% | 0.60x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.77592 | 62.84 | -0.16% | 1.32x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | SUI/USD | 0.59 | 60.98 | -0.08% | 1.40x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0493985 | 54.95 | -0.14% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | NIGHT/USD | 0.04619 | 43.04 | -0.73% | 0.13x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1470.12 | 83.62 | +0.20% | 1.03x | 55299 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

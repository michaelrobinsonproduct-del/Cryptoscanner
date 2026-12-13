# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T17:01:31.437610+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49137023121
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 121914b46a1b946711e7aae00e83ec6584b23a82 (atomic ledger/results publication)
**Ledger generation:** 4024 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78217 | 74.642 | 59.047 | +0.64% | +0.12% | 3.02x | 0.9 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.093 | 74.003 | 59.242 | +5.12% | -0.05% | 7.13x | 19.2 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SOL/USD | 57.43 | 73.195 | 58.298 | +0.60% | +0.09% | 2.45x | 1.7 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.95 | 70.674 | 72.958 | +2.80% | +0.00% | 0.77x | 3.3 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | UNI/USD | 3.9489 | 70.003 | 67.291 | +4.29% | +0.36% | 1.09x | 6.6 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02463 | 68.717 | 71.468 | +10.55% | +0.04% | 0.70x | 20.3 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | WEAK 44/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 718.31 | 68.093 | 57.774 | +0.61% | -0.06% | 2.06x | 2.9 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5018 | 59.444 | 60.694 | +1.16% | +0.04% | 0.85x | 4.8 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.20125 | 58.434 | 42.102 | +1.05% | +0.27% | 3.46x | 5.2 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1467.57 | 57.734 | 59.286 | +0.69% | +0.06% | 0.82x | 1.1 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0478743 | 52.618 | 43.366 | +0.66% | +0.14% | 1.86x | 0.5 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRX/USD | 0.275681 | 51.527 | 42.037 | +1.08% | -0.13% | 2.02x | 1.5 | 2026-12-13T17:01:23.203490+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 72.958 | 60.95 | +0.00% | 0.77x |
| 2 | KAS/USD | 71.468 | 0.02463 | +0.04% | 0.70x |
| 3 | UNI/USD | 67.291 | 3.9489 | +0.36% | 1.09x |
| 4 | NEAR/USD | 60.694 | 2.5018 | +0.04% | 0.85x |
| 5 | ETH/USD | 59.286 | 1467.57 | +0.06% | 0.82x |
| 6 | LIGHTER/USD | 59.242 | 2.093 | -0.05% | 7.13x |
| 7 | XRP/USD | 59.047 | 0.78217 | +0.12% | 3.02x |
| 8 | SOL/USD | 58.298 | 57.43 | +0.09% | 2.45x |
| 9 | ZEC/USD | 57.774 | 718.31 | -0.06% | 2.06x |
| 10 | XDG/USD | 43.366 | 0.0478743 | +0.14% | 1.86x |
| 11 | LINK/USD | 42.102 | 7.20125 | +0.27% | 3.46x |
| 12 | TRX/USD | 42.037 | 0.275681 | -0.13% | 2.02x |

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

- Persisted scans: 4024; predictions: 38516; observations: 2434804.
- Matured sampled outcomes across 1/6/24/48h: 113191; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 962 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49137023121 · **Generation:** 4024 · **Legacy run:** 49137023121
**Main quote time:** 2026-12-13T17:01:31.437610+00:00 · **Legacy report time:** 2026-12-13T17:02:25.509301+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78217 | 74.64 | +0.12% | 3.02x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD | 2.093 | 74.00 | -0.05% | 7.13x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 3 | SOL/USD ⭐ | 57.43 | 73.20 | +0.09% | 2.45x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 60.95 | 70.67 | +0.00% | 0.77x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | UNI/USD ⭐ | 3.9489 | 70.00 | +0.36% | 1.09x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | KAS/USD | 0.02463 | 68.72 | +0.04% | 0.70x | WEAK 44/100 | EXTREME 87/100 | Do nothing |
| 7 | ZEC/USD | 718.31 | 68.09 | -0.06% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.5018 | 59.44 | +0.04% | 0.85x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.20125 | 58.43 | +0.27% | 3.46x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD | 1467.57 | 57.73 | +0.06% | 0.82x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0478743 | 52.62 | +0.14% | 1.86x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 12 | TRX/USD | 0.275681 | 51.53 | -0.13% | 2.02x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9412 | 79.07 | +0.36% | 1.09x | 7377 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78242 | 66.15 | +0.12% | 3.02x | 14815 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 57.43 | 58.23 | +0.09% | 2.45x | 24528 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD, SOL/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:59:25.570231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46404342313
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8510cb9a5fcdf151cb75c69f813d2a88a9237dd4 (atomic ledger/results publication)
**Ledger generation:** 2435 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 771.1 | 79.851 | 73.381 | +2.76% | +0.53% | 1.38x | 1.8 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SKY/USD | 0.0496 | 78.933 | 73.721 | +5.87% | +1.83% | 0.61x | 2.0 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94294 | 75.507 | 58.821 | +0.55% | +0.34% | 3.99x | 0.1 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.0052 | 71.043 | 65.445 | +1.73% | +0.06% | 1.53x | 3.3 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.058381 | 57.408 | 66.467 | +1.64% | +0.14% | 0.02x | 0.1 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 71.7 | 56.506 | 58.032 | +0.53% | +0.25% | 0.72x | 1.4 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SHIB/USD | 3.691e-06 | 55.866 | 51.871 | +2.84% | +0.30% | 1.25x | 2.7 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 8 | HYPE/USD | 66.42 | 55.006 | 59.985 | +0.82% | +0.33% | 0.34x | 1.5 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.123387 | 53.570 | 53.641 | +1.12% | +0.34% | 0.82x | 0.1 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1663.88 | 52.893 | 58.922 | +0.56% | +0.08% | 0.35x | 0.1 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6585 | 51.701 | 56.578 | +0.44% | +0.20% | 0.41x | 3.0 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | KAS/USD | 0.02605 | 47.251 | 30.905 | +0.50% | +0.27% | 3.02x | 11.5 | 2026-11-30T10:59:19.342737+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 73.721 | 0.0496 | +1.83% | 0.61x |
| 2 | ZEC/USD | 73.381 | 771.1 | +0.53% | 1.38x |
| 3 | XDG/USD | 66.467 | 0.058381 | +0.14% | 0.02x |
| 4 | NEAR/USD | 65.445 | 3.0052 | +0.06% | 1.53x |
| 5 | HYPE/USD | 59.985 | 66.42 | +0.33% | 0.34x |
| 6 | ETH/USD | 58.922 | 1663.88 | +0.08% | 0.35x |
| 7 | XRP/USD | 58.821 | 0.94294 | +0.34% | 3.99x |
| 8 | SOL/USD | 58.032 | 71.7 | +0.25% | 0.72x |
| 9 | SUI/USD | 56.578 | 0.6585 | +0.20% | 0.41x |
| 10 | XLM/USD | 53.641 | 0.123387 | +0.34% | 0.82x |
| 11 | SHIB/USD | 51.871 | 3.691e-06 | +0.30% | 1.25x |
| 12 | KAS/USD | 30.905 | 0.02605 | +0.27% | 3.02x |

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

- Persisted scans: 2435; predictions: 21566; observations: 1475326.
- Matured sampled outcomes across 1/6/24/48h: 55649; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46404342313 · **Generation:** 2435 · **Legacy run:** 46404342313
**Main quote time:** 2026-11-30T10:59:25.570231+00:00 · **Legacy report time:** 2026-11-30T11:00:30.551378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 771.1 | 79.85 | +0.53% | 1.38x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | SKY/USD | 0.0496 | 78.93 | +1.83% | 0.61x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |
| 3 | XRP/USD | 0.94294 | 75.51 | +0.34% | 3.99x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 3.0052 | 71.04 | +0.06% | 1.53x | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD | 0.058381 | 57.41 | +0.14% | 0.02x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 71.7 | 56.51 | +0.25% | 0.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | SHIB/USD ⭐ | 3.691e-06 | 55.87 | +0.30% | 1.25x | STRONG 73/100 | HIGH 67/100 | Watch |
| 8 | HYPE/USD | 66.42 | 55.01 | +0.33% | 0.34x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.123387 | 53.57 | +0.34% | 0.82x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1663.88 | 52.89 | +0.08% | 0.35x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.6585 | 51.70 | +0.20% | 0.41x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | KAS/USD | 0.02605 | 47.25 | +0.27% | 3.02x | STRONG 74/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 772.99 | 83.45 | +0.30% | 2.79x | 24946 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SHIB/USD ⭐ | 3.694e-06 | 65.25 | +0.60% | 1.57x | 2387 | STRONG 88/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, SHIB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

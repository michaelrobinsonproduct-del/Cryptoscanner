# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T07:26:58.894126+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46598100836
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e6dd0f4fb888f0b4e0675d4ca534739d8f8b58d2 (atomic ledger/results publication)
**Ledger generation:** 2556 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.376 | 101.262 | 96.014 | +8.21% | +0.35% | 1.35x | 8.0 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002909 | 80.253 | 71.253 | +3.78% | +0.21% | 1.80x | 10.3 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.0893 | 77.826 | 71.081 | +6.97% | -0.54% | 1.94x | 21.4 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | LINK/USD | 9.32994 | 77.625 | 62.730 | +1.41% | -0.02% | 3.30x | 4.3 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 60505 | 76.440 | 66.361 | +1.62% | -0.00% | 2.01x | 0.0 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1698.64 | 71.395 | 69.766 | +2.11% | +0.12% | 1.10x | 0.1 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NEAR/USD | 3.2574 | 70.953 | 79.910 | +3.82% | -0.04% | 0.12x | 3.7 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 68.77 | 63.167 | 62.512 | +1.18% | -0.13% | 1.13x | 1.5 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.15023 | 61.361 | 63.797 | +2.07% | -0.25% | 0.88x | 4.4 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | BNB/USD | 561.15 | 60.744 | 45.887 | +1.34% | -0.03% | 3.00x | 0.9 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95348 | 58.861 | 62.984 | +1.23% | +0.19% | 0.49x | 1.3 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.775 | 53.762 | 60.689 | +3.93% | -0.64% | 0.63x | 7.7 | 2026-12-01T07:26:50.019414+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.014 | 26.376 | +0.35% | 1.35x |
| 2 | NEAR/USD | 79.910 | 3.2574 | -0.04% | 0.12x |
| 3 | PUMP/USD | 71.253 | 0.002909 | +0.21% | 1.80x |
| 4 | USELESS/USD | 71.081 | 0.0893 | -0.54% | 1.94x |
| 5 | ETH/USD | 69.766 | 1698.64 | +0.12% | 1.10x |
| 6 | XBT/USD | 66.361 | 60505 | -0.00% | 2.01x |
| 7 | ADA/USD | 63.797 | 0.15023 | -0.25% | 0.88x |
| 8 | XRP/USD | 62.984 | 0.95348 | +0.19% | 0.49x |
| 9 | LINK/USD | 62.730 | 9.32994 | -0.02% | 3.30x |
| 10 | HYPE/USD | 62.512 | 68.77 | -0.13% | 1.13x |
| 11 | TRUMP/USD | 60.689 | 0.775 | -0.64% | 0.63x |
| 12 | BNB/USD | 45.887 | 561.15 | -0.03% | 3.00x |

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

- Persisted scans: 2556; predictions: 22868; observations: 1549105.
- Matured sampled outcomes across 1/6/24/48h: 60335; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46598100836 · **Generation:** 2556 · **Legacy run:** 46598100836
**Main quote time:** 2026-12-01T07:26:58.894126+00:00 · **Legacy report time:** 2026-12-01T07:27:55.805489+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.376 | 101.26 | +0.35% | 1.35x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002909 | 80.25 | +0.21% | 1.80x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | USELESS/USD | 0.0893 | 77.83 | -0.54% | 1.94x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 4 | LINK/USD | 9.32994 | 77.63 | -0.02% | 3.30x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 60505 | 76.44 | -0.00% | 2.01x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1698.64 | 71.40 | +0.12% | 1.10x | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | NEAR/USD | 3.2574 | 70.95 | -0.04% | 0.12x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 68.77 | 63.17 | -0.13% | 1.13x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.15023 | 61.36 | -0.25% | 0.88x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | BNB/USD | 561.15 | 60.74 | -0.03% | 3.00x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.95348 | 58.86 | +0.19% | 0.49x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRUMP/USD | 0.775 | 53.76 | -0.64% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.376 | 87.45 | +0.35% | 1.35x | 10827 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002916 | 85.83 | +0.21% | 1.80x | 6335 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1700.11 | 79.08 | +0.12% | 1.10x | 48890 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

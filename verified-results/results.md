# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:08:39.851210+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46959214893
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 026731130afcdb203b6c26947df1df911a3296a6 (atomic ledger/results publication)
**Ledger generation:** 2771 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006528 | 72.463 | 73.060 | +6.70% | +0.29% | 0.80x | 7.7 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6701 | 65.295 | 51.560 | +0.42% | -0.25% | 3.03x | 3.0 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00897 | 61.231 | 61.625 | +4.06% | +0.00% | 0.96x | 22.3 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1674.26 | 60.063 | 60.282 | +0.76% | -0.06% | 1.01x | 0.1 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | RARE/USD | 0.01133 | 57.099 | 63.900 | +9.15% | +0.00% | 0.32x | 26.5 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.291377 | 51.356 | 46.341 | +1.08% | -0.02% | 1.51x | 1.4 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AUD/USD | 0.66427 | 51.006 | 35.916 | +0.29% | +0.02% | 4.06x | 0.8 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TAO/USD | 184.2218 | 49.736 | 58.159 | +1.43% | -0.01% | 0.16x | 4.3 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 8.98435 | 48.120 | 53.431 | +0.88% | -0.18% | 0.56x | 1.0 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | FIGHT/USD | 0.0256 | 47.846 | 52.633 | +2.36% | -0.55% | 0.79x | 27.4 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.8634 | 45.841 | 42.539 | +1.07% | +0.00% | 1.33x | 4.1 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SPX/USD | 0.2784 | 43.078 | 28.616 | +0.69% | -0.11% | 3.07x | 14.4 | 2026-12-02T20:08:31.989767+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 73.060 | 0.006528 | +0.29% | 0.80x |
| 2 | RARE/USD | 63.900 | 0.01133 | +0.00% | 0.32x |
| 3 | MON/USD | 61.625 | 0.00897 | +0.00% | 0.96x |
| 4 | ETH/USD | 60.282 | 1674.26 | -0.06% | 1.01x |
| 5 | TAO/USD | 58.159 | 184.2218 | -0.01% | 0.16x |
| 6 | LINK/USD | 53.431 | 8.98435 | -0.18% | 0.56x |
| 7 | FIGHT/USD | 52.633 | 0.0256 | -0.55% | 0.79x |
| 8 | SUI/USD | 51.560 | 0.6701 | -0.25% | 3.03x |
| 9 | TRX/USD | 46.341 | 0.291377 | -0.02% | 1.51x |
| 10 | UNI/USD | 42.539 | 4.8634 | +0.00% | 1.33x |
| 11 | AUD/USD | 35.916 | 0.66427 | +0.02% | 4.06x |
| 12 | SPX/USD | 28.616 | 0.2784 | -0.11% | 3.07x |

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

- Persisted scans: 2771; predictions: 25318; observations: 1680399.
- Matured sampled outcomes across 1/6/24/48h: 69958; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 340 (sampled only; not a success-rate estimate).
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

**Writer:** 46959214893 · **Generation:** 2771 · **Legacy run:** 46959214893
**Main quote time:** 2026-12-02T20:08:39.851210+00:00 · **Legacy report time:** 2026-12-02T20:09:31.757246+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006528 | 72.46 | +0.29% | 0.80x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 2 | SUI/USD | 0.6701 | 65.29 | -0.25% | 3.03x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00897 | 61.23 | +0.00% | 0.96x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1674.26 | 60.06 | -0.06% | 1.01x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | RARE/USD | 0.01133 | 57.10 | +0.00% | 0.32x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 6 | TRX/USD | 0.291377 | 51.36 | -0.02% | 1.51x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | AUD/USD | 0.66427 | 51.01 | +0.02% | 4.06x | STRONG 71/100 | HIGH 60/100 | Watch |
| 8 | TAO/USD | 184.2218 | 49.74 | -0.01% | 0.16x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 8.98435 | 48.12 | -0.18% | 0.56x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | FIGHT/USD | 0.0256 | 47.85 | -0.55% | 0.79x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | UNI/USD | 4.8634 | 45.84 | +0.00% | 1.33x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 12 | SPX/USD | 0.2784 | 43.08 | -0.11% | 3.07x | MODERATE 47/100 | VERY_HIGH 79/100 | Watch |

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

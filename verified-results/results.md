# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:27:51.561737+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50880006584
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cbd9e08fbf8a8c4e486048289ba72c87f17fbb77 (atomic ledger/results publication)
**Ledger generation:** 4915 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00874 | 59.877 | 70.179 | +8.98% | -2.36% | 1.15x | 11.5 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | WEAK 35/100 | EXTREME 90/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.0772 | 49.339 | 39.248 | +1.43% | +0.12% | 1.95x | 6.5 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 3 | DCR/USD | 7.479 | 49.028 | 31.607 | +0.48% | +0.48% | 8.27x | 6.7 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04607 | 42.526 | 51.750 | +3.34% | -0.76% | 0.46x | 8.7 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.64852 | 32.853 | 41.781 | +0.33% | -0.04% | 0.13x | 1.7 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.092722 | 25.541 | 33.289 | +1.07% | -0.06% | 0.25x | 10.2 | 2026-12-21T19:27:46.940667+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.179 | 0.00874 | -2.36% | 1.15x |
| 2 | SKY/USD | 51.750 | 0.04607 | -0.76% | 0.46x |
| 3 | AUD/USD | 41.781 | 0.64852 | -0.04% | 0.13x |
| 4 | CC/USD | 39.248 | 0.0772 | +0.12% | 1.95x |
| 5 | CAP/USD | 33.289 | 0.092722 | -0.06% | 0.25x |
| 6 | DCR/USD | 31.607 | 7.479 | +0.48% | 8.27x |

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

- Persisted scans: 4915; predictions: 48009; observations: 2969780.
- Matured sampled outcomes across 1/6/24/48h: 141346; gap abstentions: 48027. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50880006584 · **Generation:** 4915 · **Legacy run:** 50880006584
**Main quote time:** 2026-12-21T19:27:51.561737+00:00 · **Legacy report time:** 2026-12-21T19:28:37.637232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00874 | 59.88 | -2.36% | 1.15x | WEAK 35/100 | EXTREME 90/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.0772 | 49.34 | +0.12% | 1.95x | STRONG 70/100 | HIGH 60/100 | Watch |
| 3 | DCR/USD ⭐ | 7.479 | 49.03 | +0.48% | 8.27x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 4 | SKY/USD | 0.04607 | 42.53 | -0.76% | 0.46x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | AUD/USD | 0.64852 | 32.85 | -0.04% | 0.13x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CAP/USD | 0.092722 | 25.54 | -0.06% | 0.25x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07715 | 46.06 | +0.12% | 1.95x | 2746 | MODERATE 68/100 | HIGH 60/100 | Watch |
| 2 | DCR/USD ⭐ | 7.48 | 42.66 | +0.48% | 8.27x | 3244 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** CC/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

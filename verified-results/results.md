# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T10:08:26.838803+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47082399795
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** e5357961fe34baeac379efc1f7bcb19875ec8a1c (atomic ledger/results publication)
**Ledger generation:** 2845 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3701.27 | 75.268 | 55.456 | +1.98% | +0.96% | 20.50x | 2.2 | 2026-12-03T10:08:25.294860+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XAUT/USD | 3699.4 | 61.974 | 46.866 | +1.85% | +0.87% | 2.08x | 0.5 | 2026-12-03T10:08:25.294860+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | CT/USD | 0.1362 | 43.526 | 28.893 | +1.26% | -0.07% | 2.66x | 22.0 | 2026-12-03T10:08:25.294860+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | SPACE/USD | 0.006716 | 38.509 | 31.849 | +0.64% | +0.46% | 1.43x | 9.0 | 2026-12-03T10:08:25.294860+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 55.456 | 3701.27 | +0.96% | 20.50x |
| 2 | XAUT/USD | 46.866 | 3699.4 | +0.87% | 2.08x |
| 3 | SPACE/USD | 31.849 | 0.006716 | +0.46% | 1.43x |
| 4 | CT/USD | 28.893 | 0.1362 | -0.07% | 2.66x |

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

- Persisted scans: 2845; predictions: 26008; observations: 1725539.
- Matured sampled outcomes across 1/6/24/48h: 72669; gap abstentions: 26672. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47082399795 · **Generation:** 2845 · **Legacy run:** 47082399795
**Main quote time:** 2026-12-03T10:08:26.838803+00:00 · **Legacy report time:** 2026-12-03T10:09:24.306931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3701.27 | 75.27 | +0.96% | 20.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3699.4 | 61.97 | +0.87% | 2.08x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | CT/USD | 0.1362 | 43.53 | -0.07% | 2.66x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 4 | SPACE/USD ⭐ | 0.006716 | 38.51 | +0.46% | 1.43x | STRONG 74/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3703.5 | 75.84 | +0.96% | 20.50x | 3720 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3700.4 | 66.81 | +0.87% | 2.08x | 2445 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 3 | SPACE/USD ⭐ | 0.006701 | 31.25 | +0.46% | 1.43x | 6754 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

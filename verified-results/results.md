# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T18:12:48.636949+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50865918069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 21e47004d35375a12d5c276adba4bfda55c5cbec (atomic ledger/results publication)
**Ledger generation:** 4908 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04596 | 51.894 | 48.758 | +3.10% | +0.48% | 1.07x | 10.9 | 2026-12-21T18:12:46.144997+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3219 | 48.691 | 52.034 | +3.21% | -0.34% | 0.84x | 3.1 | 2026-12-21T18:12:46.144997+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | CAP/USD | 0.093479 | 48.552 | 41.184 | +1.90% | +0.69% | 1.39x | 6.1 | 2026-12-21T18:12:46.144997+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64862 | 40.754 | 40.023 | +0.35% | -0.00% | 1.08x | 1.2 | 2026-12-21T18:12:46.144997+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 52.034 | 0.3219 | -0.34% | 0.84x |
| 2 | SKY/USD | 48.758 | 0.04596 | +0.48% | 1.07x |
| 3 | CAP/USD | 41.184 | 0.093479 | +0.69% | 1.39x |
| 4 | AUD/USD | 40.023 | 0.64862 | -0.00% | 1.08x |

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

- Persisted scans: 4908; predictions: 47963; observations: 2965552.
- Matured sampled outcomes across 1/6/24/48h: 141276; gap abstentions: 47908. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50865918069 · **Generation:** 4908 · **Legacy run:** 50865918069
**Main quote time:** 2026-12-21T18:12:48.636949+00:00 · **Legacy report time:** 2026-12-21T18:13:33.314484+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04596 | 51.89 | +0.48% | 1.07x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 2 | ENSO/USD | 0.3219 | 48.69 | -0.34% | 0.84x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | CAP/USD ⭐ | 0.093479 | 48.55 | +0.69% | 1.39x | STRONG 79/100 | HIGH 67/100 | Watch |
| 4 | AUD/USD | 0.64862 | 40.75 | -0.00% | 1.08x | WEAK 30/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04603 | 66.25 | +0.48% | 1.07x | 3750 | STRONG 78/100 | HIGH 67/100 | Watch |
| 2 | CAP/USD ⭐ | 0.093589 | 48.45 | +0.69% | 1.39x | 2406 | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** SKY/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

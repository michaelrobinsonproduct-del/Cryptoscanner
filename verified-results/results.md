# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T00:05:46.921013+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51690028611
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 649bf1261d5e481204f291887f62592e79aec07c (atomic ledger/results publication)
**Ledger generation:** 5324 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.66343 | 46.242 | 43.252 | +0.79% | +0.90% | 0.85x | 8.7 | 2026-12-25T00:05:39.657214+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03641 | 40.851 | 49.085 | +0.28% | +0.00% | 0.18x | 2.7 | 2026-12-25T00:05:39.657214+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.591 | 31.426 | 32.255 | +0.31% | +0.15% | 0.84x | 11.6 | 2026-12-25T00:05:39.657214+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 4 | ZBCN/USD | 0.001426 | 28.547 | 24.817 | +1.13% | +0.85% | 0.95x | 28.1 | 2026-12-25T00:05:39.657214+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | XCN/USD | 0.00273 | 21.505 | 21.686 | +0.26% | +0.00% | 0.98x | 29.4 | 2026-12-25T00:05:39.657214+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 49.085 | 0.03641 | +0.00% | 0.18x |
| 2 | DGAI/USD | 43.252 | 0.66343 | +0.90% | 0.85x |
| 3 | LIGHTER/USD | 32.255 | 2.591 | +0.15% | 0.84x |
| 4 | ZBCN/USD | 24.817 | 0.001426 | +0.85% | 0.95x |
| 5 | XCN/USD | 21.686 | 0.00273 | +0.00% | 0.98x |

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

- Persisted scans: 5324; predictions: 51623; observations: 3215183.
- Matured sampled outcomes across 1/6/24/48h: 153326; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51690028611 · **Generation:** 5324 · **Legacy run:** 51690028611
**Main quote time:** 2026-12-25T00:05:46.921013+00:00 · **Legacy report time:** 2026-12-25T00:06:11.702980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.66343 | 46.24 | +0.90% | 0.85x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03641 | 40.85 | +0.00% | 0.18x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 3 | LIGHTER/USD | 2.591 | 31.43 | +0.15% | 0.84x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 4 | ZBCN/USD | 0.001426 | 28.55 | +0.85% | 0.95x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 5 | XCN/USD | 0.00273 | 21.50 | +0.00% | 0.98x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003189 | 41.67 | +0.22% | 2.98x | 7236 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

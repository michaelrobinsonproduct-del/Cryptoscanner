# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T03:21:55.057227+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52049238817
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f5401d6aa672bae8f45efb911a3d4bb0ee3ac64c (atomic ledger/results publication)
**Ledger generation:** 5534 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09058 | 51.428 | 35.266 | +0.33% | +0.23% | 4.02x | 3.3 | 2026-12-27T03:21:52.476786+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03894 | 49.697 | 47.219 | +1.56% | +0.54% | 0.98x | 2.6 | 2026-12-27T03:21:52.476786+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.69144 | 38.791 | 37.285 | +0.34% | +0.27% | 1.01x | 16.9 | 2026-12-27T03:21:52.476786+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10662 | 38.112 | 42.874 | +0.43% | +0.16% | 0.44x | 1.9 | 2026-12-27T03:21:52.476786+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 47.219 | 0.03894 | +0.54% | 0.98x |
| 2 | ALGO/USD | 42.874 | 0.10662 | +0.16% | 0.44x |
| 3 | DGAI/USD | 37.285 | 0.69144 | +0.27% | 1.01x |
| 4 | CC/USD | 35.266 | 0.09058 | +0.23% | 4.02x |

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

- Persisted scans: 5534; predictions: 53365; observations: 3341834.
- Matured sampled outcomes across 1/6/24/48h: 161772; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52049238817 · **Generation:** 5534 · **Legacy run:** 52049238817
**Main quote time:** 2026-12-27T03:21:55.057227+00:00 · **Legacy report time:** 2026-12-27T03:22:24.926821+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09058 | 51.43 | +0.23% | 4.02x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03894 | 49.70 | +0.54% | 0.98x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.69144 | 38.79 | +0.27% | 1.01x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 4 | ALGO/USD | 0.10662 | 38.11 | +0.16% | 0.44x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09081 | 40.50 | +0.23% | 4.02x | 5961 | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.69172 | 35.48 | +0.27% | 1.01x | 36679 | MODERATE 58/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

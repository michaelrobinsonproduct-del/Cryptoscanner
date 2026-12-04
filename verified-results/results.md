# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T03:24:32.911889+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47258314996
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e1d2a6487da1a86cae00dc26ff8bb0851ee4d1dd (atomic ledger/results publication)
**Ledger generation:** 2944 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09677 | 64.147 | 69.131 | +2.98% | -0.36% | 0.68x | 13.5 | 2026-12-04T03:24:28.078473+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 2 | PEARL/USD | 1.5638 | 57.452 | 43.175 | +0.49% | +1.70% | 1.58x | 17.3 | 2026-12-04T03:24:28.078473+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.8527 | 53.199 | 57.060 | +0.36% | -0.07% | 0.65x | 0.9 | 2026-12-04T03:24:28.078473+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.8222 | 35.425 | 41.160 | +0.45% | -1.36% | 1.11x | 7.3 | 2026-12-04T03:24:28.078473+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | FLR/USD | 0.004446 | 25.221 | 31.587 | +0.47% | -0.27% | 0.50x | 11.2 | 2026-12-04T03:24:28.078473+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 69.131 | 0.09677 | -0.36% | 0.68x |
| 2 | XRP/USD | 57.060 | 0.8527 | -0.07% | 0.65x |
| 3 | PEARL/USD | 43.175 | 1.5638 | +1.70% | 1.58x |
| 4 | TRUMP/USD | 41.160 | 0.8222 | -1.36% | 1.11x |
| 5 | FLR/USD | 31.587 | 0.004446 | -0.27% | 0.50x |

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

- Persisted scans: 2944; predictions: 26965; observations: 1785857.
- Matured sampled outcomes across 1/6/24/48h: 74205; gap abstentions: 29120. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47258314996 · **Generation:** 2944 · **Legacy run:** 47258314996
**Main quote time:** 2026-12-04T03:24:32.911889+00:00 · **Legacy report time:** 2026-12-04T03:25:36.950105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09677 | 64.15 | -0.36% | 0.68x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 2 | PEARL/USD ⭐ | 1.5638 | 57.45 | +1.70% | 1.58x | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD | 0.8527 | 53.20 | -0.07% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | TRUMP/USD | 0.8222 | 35.43 | -1.36% | 1.11x | WEAK 28/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | FLR/USD | 0.004446 | 25.22 | -0.27% | 0.50x | WEAK 13/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5624 | 43.97 | +1.76% | 1.21x | 18421 | MODERATE 62/100 | HIGH 68/100 | Watch |
| 2 | ADA/USD | 0.140825 | 41.64 | +0.14% | 1.38x | 20056 | MODERATE 56/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

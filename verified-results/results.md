# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:42:51.686489+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46804179401
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** bb1ad42c9f5ab3d6cc69d0be44b767ac7b875af4 (atomic ledger/results publication)
**Ledger generation:** 2677 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02699 | 85.959 | 71.613 | +7.92% | +1.12% | 1.87x | 41.0 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | XMR/USD | 392.4 | 66.339 | 51.403 | +1.09% | -0.01% | 2.58x | 22.5 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | BERA/USD | 0.0826 | 64.386 | 58.444 | +4.69% | +1.23% | 0.98x | 12.0 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | ATOM/USD | 1.1867 | 52.272 | 36.850 | +1.10% | +0.08% | 3.05x | 7.6 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 5 | LTC/USD | 43.08 | 51.751 | 51.253 | +0.61% | +0.02% | 1.04x | 4.6 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 6 | WLFI/USD | 0.01476 | 47.841 | 52.597 | +3.72% | -0.47% | 0.76x | 20.4 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | RE/USD | 0.2169 | 44.383 | 45.001 | +3.33% | -0.70% | 1.29x | 19.4 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.289549 | 42.380 | 46.180 | +0.44% | +0.02% | 0.61x | 0.0 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CT/USD | 0.135 | 37.301 | 26.002 | +0.37% | +0.00% | 2.13x | 14.8 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | W/USD | 0.009012 | 30.495 | 34.681 | +0.93% | +0.11% | 0.53x | 7.8 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | BASED/USD | 0.04388 | 27.007 | 33.396 | +1.48% | -0.77% | 0.74x | 15.9 | 2026-12-02T03:42:44.599297+00:00 | Not calibrated | WEAK 14/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 71.613 | 0.02699 | +1.12% | 1.87x |
| 2 | BERA/USD | 58.444 | 0.0826 | +1.23% | 0.98x |
| 3 | WLFI/USD | 52.597 | 0.01476 | -0.47% | 0.76x |
| 4 | XMR/USD | 51.403 | 392.4 | -0.01% | 2.58x |
| 5 | LTC/USD | 51.253 | 43.08 | +0.02% | 1.04x |
| 6 | TRX/USD | 46.180 | 0.289549 | +0.02% | 0.61x |
| 7 | RE/USD | 45.001 | 0.2169 | -0.70% | 1.29x |
| 8 | ATOM/USD | 36.850 | 1.1867 | +0.08% | 3.05x |
| 9 | W/USD | 34.681 | 0.009012 | +0.11% | 0.53x |
| 10 | BASED/USD | 33.396 | 0.04388 | -0.77% | 0.74x |
| 11 | CT/USD | 26.002 | 0.135 | +0.00% | 2.13x |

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

- Persisted scans: 2677; predictions: 24238; observations: 1622983.
- Matured sampled outcomes across 1/6/24/48h: 65525; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 269 (sampled only; not a success-rate estimate).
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

**Writer:** 46804179401 · **Generation:** 2677 · **Legacy run:** 46804179401
**Main quote time:** 2026-12-02T03:42:51.686489+00:00 · **Legacy report time:** 2026-12-02T03:43:52.609412+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02699 | 85.96 | +1.12% | 1.87x | STRONG 83/100 | VERY_HIGH 77/100 | Watch |
| 2 | XMR/USD | 392.4 | 66.34 | -0.01% | 2.58x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 3 | BERA/USD | 0.0826 | 64.39 | +1.23% | 0.98x | MODERATE 57/100 | VERY_HIGH 80/100 | Watch |
| 4 | ATOM/USD ⭐ | 1.1867 | 52.27 | +0.08% | 3.05x | STRONG 81/100 | HIGH 60/100 | Watch |
| 5 | LTC/USD | 43.08 | 51.75 | +0.02% | 1.04x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 6 | WLFI/USD | 0.01476 | 47.84 | -0.47% | 0.76x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | RE/USD | 0.2169 | 44.38 | -0.70% | 1.29x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | TRX/USD | 0.289549 | 42.38 | +0.02% | 0.61x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 9 | CT/USD | 0.135 | 37.30 | +0.00% | 2.13x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 10 | W/USD | 0.009012 | 30.50 | +0.11% | 0.53x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 11 | BASED/USD | 0.04388 | 27.01 | -0.77% | 0.74x | WEAK 14/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02679 | 87.05 | +1.12% | 1.87x | 9893 | STRONG 84/100 | VERY_HIGH 77/100 | Watch |
| 2 | ATOM/USD ⭐ | 1.1878 | 44.45 | +0.08% | 3.05x | 2413 | STRONG 72/100 | HIGH 66/100 | Watch |

**Same-run overlap:** FIGHT/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

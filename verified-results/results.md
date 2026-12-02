# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T22:30:50.854838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46984652416
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 70fa9c5891765e973674746abde510dcb4c0742d (atomic ledger/results publication)
**Ledger generation:** 2784 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006527 | 88.179 | 73.755 | +6.69% | +0.58% | 2.15x | 6.1 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | STRONG 99/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2424 | 72.087 | 73.814 | +3.00% | -0.33% | 0.99x | 4.3 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 3 | MON/USD | 0.0091 | 68.906 | 72.522 | +5.57% | -0.11% | 0.69x | 22.0 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | PONS/USD | 0.1234 | 67.194 | 72.127 | +6.66% | +0.82% | 0.10x | 8.1 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XMR/USD | 393.4 | 66.389 | 59.724 | +1.35% | -1.05% | 2.19x | 9.4 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 6 | XAUT/USD | 3649.1 | 59.670 | 44.574 | +1.67% | +0.02% | 126.10x | 0.3 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 2.9073 | 57.934 | 48.494 | +2.43% | +0.36% | 1.76x | 18.6 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRX/USD | 0.291156 | 53.684 | 44.977 | +1.00% | +0.00% | 1.87x | 1.2 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 184.6081 | 52.070 | 57.487 | +1.64% | -0.15% | 0.54x | 7.3 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SYRUP/USD | 0.076 | 44.065 | 45.241 | +2.11% | -0.94% | 1.35x | 1.3 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | LINK/USD | 8.92829 | 42.009 | 47.661 | +0.25% | -0.05% | 0.46x | 2.6 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.66419 | 34.706 | 36.385 | +0.28% | -0.02% | 0.84x | 0.8 | 2026-12-02T22:30:42.680963+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 73.814 | 3.2424 | -0.33% | 0.99x |
| 2 | SPACE/USD | 73.755 | 0.006527 | +0.58% | 2.15x |
| 3 | MON/USD | 72.522 | 0.0091 | -0.11% | 0.69x |
| 4 | PONS/USD | 72.127 | 0.1234 | +0.82% | 0.10x |
| 5 | XMR/USD | 59.724 | 393.4 | -1.05% | 2.19x |
| 6 | TAO/USD | 57.487 | 184.6081 | -0.15% | 0.54x |
| 7 | PIEVERSE/USD | 48.494 | 2.9073 | +0.36% | 1.76x |
| 8 | LINK/USD | 47.661 | 8.92829 | -0.05% | 0.46x |
| 9 | SYRUP/USD | 45.241 | 0.076 | -0.94% | 1.35x |
| 10 | TRX/USD | 44.977 | 0.291156 | +0.00% | 1.87x |
| 11 | XAUT/USD | 44.574 | 3649.1 | +0.02% | 126.10x |
| 12 | AUD/USD | 36.385 | 0.66419 | -0.02% | 0.84x |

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

- Persisted scans: 2784; predictions: 25474; observations: 1688329.
- Matured sampled outcomes across 1/6/24/48h: 70542; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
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

**Writer:** 46984652416 · **Generation:** 2784 · **Legacy run:** 46984652416
**Main quote time:** 2026-12-02T22:30:50.854838+00:00 · **Legacy report time:** 2026-12-02T22:32:07.656637+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006527 | 88.18 | +0.58% | 2.15x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NEAR/USD | 3.2424 | 72.09 | -0.33% | 0.99x | WEAK 41/100 | HIGH 68/100 | Watch |
| 3 | MON/USD | 0.0091 | 68.91 | -0.11% | 0.69x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 4 | PONS/USD | 0.1234 | 67.19 | +0.82% | 0.10x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 5 | XMR/USD | 393.4 | 66.39 | -1.05% | 2.19x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 6 | XAUT/USD | 3649.1 | 59.67 | +0.02% | 126.10x | STRONG 75/100 | HIGH 60/100 | Watch |
| 7 | PIEVERSE/USD ⭐ | 2.9073 | 57.93 | +0.36% | 1.76x | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 8 | TRX/USD | 0.291156 | 53.68 | +0.00% | 1.87x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 184.6081 | 52.07 | -0.15% | 0.54x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SYRUP/USD | 0.076 | 44.06 | -0.94% | 1.35x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 11 | LINK/USD | 8.92829 | 42.01 | -0.05% | 0.46x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AUD/USD | 0.66419 | 34.71 | -0.02% | 0.84x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006513 | 77.44 | +0.58% | 2.15x | 6101 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 2.9073 | 61.77 | +0.36% | 1.76x | 5015 | STRONG 81/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** SPACE/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.

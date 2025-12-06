# models.py

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class BotProfile(db.Model):
    __tablename__ = "bot_profiles"

    id = db.Column(db.Integer, primary_key=True)

    # Kimlik
    bot_key = db.Column(db.String(64), nullable=False)      # GLDM_V3B, SIVR_V3B, POWER_GROWTH...
    symbol = db.Column(db.String(64), nullable=False)       # GLDM, SIVR, NVDA,MSFT,AMZN...
    timeframe = db.Column(db.String(16), nullable=False)    # '4H', '1D' vs.

    # Hesap ve portföy
    account_id = db.Column(db.String(32), nullable=False)   # U7960949, U14813758...
    portfolio = db.Column(db.String(32), nullable=False)    # growth, gold, power_etf

    # Emir modu: sabit USD mi, yoksa portföy yüzdesi mi?
    order_mode = db.Column(db.String(16), nullable=False, default="USD")  # 'USD' veya 'PCT_EQUITY'
    usd_per_order = db.Column(db.Numeric(12, 2), nullable=True)          # order_mode=USD iken kullan
    pct_per_order = db.Column(db.Numeric(6, 4), nullable=True)           # order_mode=PCT_EQUITY iken kullan (%0.004 gibi)

    # Risk ayarları
    max_open_trades = db.Column(db.Integer, nullable=False, default=3)
    tp_percent = db.Column(db.Numeric(6, 3), nullable=False, default=2.4)
    sl_percent = db.Column(db.Numeric(6, 3), nullable=False, default=2.0)
    daily_loss_pct = db.Column(db.Numeric(6, 3), nullable=True)          # -2.5 gibi (opsiyonel)

    note = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint(
            "bot_key", "symbol", "timeframe", "account_id", "portfolio",
            name="uq_botprofile_identity"
        ),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "bot_key": self.bot_key,
            "symbol": self.symbol,
            "timeframe": self.timeframe,
            "account_id": self.account_id,
            "portfolio": self.portfolio,
            "order_mode": self.order_mode,
            "usd_per_order": float(self.usd_per_order) if self.usd_per_order is not None else None,
            "pct_per_order": float(self.pct_per_order) if self.pct_per_order is not None else None,
            "max_open_trades": self.max_open_trades,
            "tp_percent": float(self.tp_percent) if self.tp_percent is not None else None,
            "sl_percent": float(self.sl_percent) if self.sl_percent is not None else None,
            "daily_loss_pct": float(self.daily_loss_pct) if self.daily_loss_pct is not None else None,
            "note": self.note,
            "is_active": self.is_active,
        }

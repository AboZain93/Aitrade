import os
import logging
from datetime import datetime, timezone
from typing import List, Optional
import uuid
import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
from contextlib import asynccontextmanager

# إعداد التطبيق
app = FastAPI(title="منصة التداول الذكية", description="منصة التداول المدعومة بالذكاء الاصطناعي")

# إعداد CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# إعداد قاعدة البيانات
mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017")
db_name = os.getenv("DB_NAME", "trading_platform")
client = MongoClient(mongo_url)
db = client[db_name]

# إعداد Telegram
TELEGRAM_TOKEN = "7941519639:AAHTOAxOP61HiV1bYsM8ICEw3YV4X1qsMno"
TELEGRAM_USER_ID = "1039954480"

# نماذج البيانات
class TradingRecommendation(BaseModel):
    id: Optional[str] = None
    platform: str
    asset_type: str  # forex, crypto, stocks, commodities, binary_options
    symbol: str
    direction: str  # buy/sell/call/put
    entry_price: Optional[float] = None
    target_price: Optional[float] = None
    stop_loss: Optional[float] = None
    confidence_level: float  # 0-100
    time_frame: str  # 5min, 15min, 1h, 4h, 1d
    analysis_type: str  # manual/ai
    reasoning: str
    timestamp: Optional[datetime] = None
    status: str = "active"  # active, closed, cancelled
    result: Optional[str] = None  # win/loss

class MarketData(BaseModel):
    symbol: str
    price: float
    change: float
    change_percent: float
    volume: float
    timestamp: datetime

class Settings(BaseModel):
    id: str = "main_settings"
    selected_platform: str = "binance"
    telegram_enabled: bool = True
    language: str = "ar"
    theme: str = "dark"
    ai_analysis_enabled: bool = True
    # إعدادات الإشارات التلقائية
    auto_signals_enabled: bool = False
    signals_interval_minutes: int = 30  # الفترة الزمنية بين الإشارات بالدقائق
    minimum_confidence_level: float = 75.0  # الحد الأدنى لنسبة الثقة المطلوبة
    max_daily_signals: int = 10  # الحد الأقصى للإشارات اليومية
    trading_hours_start: str = "09:00"  # بداية ساعات التداول
    trading_hours_end: str = "17:00"  # نهاية ساعات التداول

# Helper Functions
def send_telegram_message(message: str, chat_id: str = TELEGRAM_USER_ID):
    """إرسال رسالة إلى Telegram"""
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        data = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "HTML"
        }
        response = httpx.post(url, data=data)
        return response.status_code == 200
    except Exception as e:
        logging.error(f"خطأ في إرسال رسالة Telegram: {e}")
        return False

def format_recommendation_message(rec: TradingRecommendation, lang="ar"):
    """تنسيق رسالة التوصية"""
    if lang == "ar":
        message = f"""
🎯 <b>توصية تداول جديدة</b>

📊 المنصة: {rec.platform}
💰 الأصل: {rec.symbol}
📈 الاتجاه: {rec.direction}
💵 سعر الدخول: {rec.entry_price or 'السوق'}
🎯 الهدف: {rec.target_price or 'غير محدد'}
⛔ وقف الخسارة: {rec.stop_loss or 'غير محدد'}
📊 مستوى الثقة: {rec.confidence_level}%
⏰ الإطار الزمني: {rec.time_frame}
🤖 النوع: {'الذكاء الاصطناعي' if rec.analysis_type == 'ai' else 'يدوي'}

📝 التحليل: {rec.reasoning}

⏱️ الوقت: {rec.timestamp.strftime('%Y-%m-%d %H:%M:%S')}
"""
    else:
        message = f"""
🎯 <b>New Trading Recommendation</b>

📊 Platform: {rec.platform}
💰 Asset: {rec.symbol}
📈 Direction: {rec.direction}
💵 Entry: {rec.entry_price or 'Market'}
🎯 Target: {rec.target_price or 'N/A'}
⛔ Stop Loss: {rec.stop_loss or 'N/A'}
📊 Confidence: {rec.confidence_level}%
⏰ Timeframe: {rec.time_frame}
🤖 Type: {'AI Analysis' if rec.analysis_type == 'ai' else 'Manual'}

📝 Analysis: {rec.reasoning}

⏱️ Time: {rec.timestamp.strftime('%Y-%m-%d %H:%M:%S')}
"""
    return message

# API Endpoints
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc)}

@app.post("/api/recommendations")
async def create_recommendation(recommendation: TradingRecommendation):
    """إنشاء توصية جديدة"""
    try:
        # إنشاء ID فريد
        recommendation.id = str(uuid.uuid4())
        recommendation.timestamp = datetime.now(timezone.utc)
        
        # حفظ في قاعدة البيانات
        result = db.recommendations.insert_one(recommendation.dict())
        
        # إرسال إلى Telegram إذا كان مفعلاً
        settings = db.settings.find_one({"id": "main_settings"}) or {"telegram_enabled": True, "language": "ar"}
        
        if settings.get("telegram_enabled", True):
            message = format_recommendation_message(recommendation, settings.get("language", "ar"))
            send_telegram_message(message)
        
        return {"success": True, "id": recommendation.id}
    except Exception as e:
        logging.error(f"خطأ في إنشاء التوصية: {e}")
        raise HTTPException(status_code=500, detail="خطأ في إنشاء التوصية")

@app.get("/api/recommendations")
async def get_recommendations(limit: int = 50, skip: int = 0):
    """الحصول على التوصيات"""
    try:
        recommendations = list(
            db.recommendations.find()
            .sort("timestamp", -1)
            .skip(skip)
            .limit(limit)
        )
        
        # تحويل ObjectId إلى string
        for rec in recommendations:
            rec["_id"] = str(rec["_id"])
        
        return {"recommendations": recommendations}
    except Exception as e:
        logging.error(f"خطأ في جلب التوصيات: {e}")
        raise HTTPException(status_code=500, detail="خطأ في جلب التوصيات")

@app.put("/api/recommendations/{recommendation_id}/result")
async def update_recommendation_result(recommendation_id: str, result: str):
    """تحديث نتيجة التوصية"""
    try:
        db.recommendations.update_one(
            {"id": recommendation_id},
            {"$set": {"result": result, "status": "closed"}}
        )
        return {"success": True}
    except Exception as e:
        logging.error(f"خطأ في تحديث النتيجة: {e}")
        raise HTTPException(status_code=500, detail="خطأ في تحديث النتيجة")

@app.get("/api/market-data")
async def get_market_data():
    """الحصول على بيانات السوق (بيانات تجريبية للآن)"""
    try:
        # بيانات تجريبية - سيتم استبدالها بـ API حقيقي لاحقاً
        market_data = [
            {"symbol": "EURUSD", "price": 1.0845, "change": 0.0012, "change_percent": 0.11, "volume": 1250000},
            {"symbol": "GBPUSD", "price": 1.2654, "change": -0.0034, "change_percent": -0.27, "volume": 980000},
            {"symbol": "USDJPY", "price": 149.87, "change": 0.45, "change_percent": 0.30, "volume": 1850000},
            {"symbol": "BTCUSDT", "price": 43250.50, "change": 1250.30, "change_percent": 2.98, "volume": 25600},
            {"symbol": "ETHUSDT", "price": 2680.75, "change": -45.20, "change_percent": -1.66, "volume": 18900},
            {"symbol": "XAUUSD", "price": 2035.40, "change": 12.80, "change_percent": 0.63, "volume": 450000}
        ]
        
        return {"market_data": market_data, "timestamp": datetime.now(timezone.utc)}
    except Exception as e:
        logging.error(f"خطأ في جلب بيانات السوق: {e}")
        raise HTTPException(status_code=500, detail="خطأ في جلب بيانات السوق")

@app.get("/api/analytics")
async def get_analytics():
    """الحصول على الإحصائيات"""
    try:
        total_recs = db.recommendations.count_documents({})
        ai_recs = db.recommendations.count_documents({"analysis_type": "ai"})
        manual_recs = db.recommendations.count_documents({"analysis_type": "manual"})
        
        # حساب نسبة النجاح
        winning_recs = db.recommendations.count_documents({"result": "win"})
        losing_recs = db.recommendations.count_documents({"result": "loss"})
        total_closed = winning_recs + losing_recs
        success_rate = (winning_recs / total_closed * 100) if total_closed > 0 else 0
        
        # أفضل الأصول
        pipeline = [
            {"$match": {"result": "win"}},
            {"$group": {"_id": "$symbol", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": 5}
        ]
        best_assets = list(db.recommendations.aggregate(pipeline))
        
        analytics = {
            "total_recommendations": total_recs,
            "ai_recommendations": ai_recs,
            "manual_recommendations": manual_recs,
            "success_rate": round(success_rate, 2),
            "winning_trades": winning_recs,
            "losing_trades": losing_recs,
            "best_assets": best_assets
        }
        
        return {"analytics": analytics}
    except Exception as e:
        logging.error(f"خطأ في جلب الإحصائيات: {e}")
        raise HTTPException(status_code=500, detail="خطأ في جلب الإحصائيات")

@app.get("/api/settings")
async def get_settings():
    """الحصول على الإعدادات"""
    try:
        settings = db.settings.find_one({"id": "main_settings"})
        if not settings:
            # إنشاء إعدادات افتراضية
            default_settings = {
                "id": "main_settings",
                "selected_platform": "binance",
                "telegram_enabled": True,
                "language": "ar",
                "theme": "dark",
                "ai_analysis_enabled": True,
                "auto_signals_enabled": False,
                "signals_interval_minutes": 30,
                "minimum_confidence_level": 75.0,
                "max_daily_signals": 10,
                "trading_hours_start": "09:00",
                "trading_hours_end": "17:00"
            }
            db.settings.insert_one(default_settings)
            settings = default_settings
        
        settings["_id"] = str(settings["_id"]) if "_id" in settings else None
        return {"settings": settings}
    except Exception as e:
        logging.error(f"خطأ في جلب الإعدادات: {e}")
        raise HTTPException(status_code=500, detail="خطأ في جلب الإعدادات")

@app.put("/api/settings")
async def update_settings(settings: Settings):
    """تحديث الإعدادات"""
    try:
        db.settings.update_one(
            {"id": "main_settings"},
            {"$set": settings.dict()},
            upsert=True
        )
        return {"success": True}
    except Exception as e:
        logging.error(f"خطأ في تحديث الإعدادات: {e}")
        raise HTTPException(status_code=500, detail="خطأ في تحديث الإعدادات")

@app.post("/api/ai-analysis")
async def trigger_ai_analysis():
    """تشغيل التحليل بالذكاء الاصطناعي"""
    try:
        # محاكاة تحليل الذكاء الاصطناعي - سيتم تطويره لاحقاً
        
        # أمثلة توصيات من الذكاء الاصطناعي
        ai_recommendations = [
            {
                "platform": "binance",
                "asset_type": "forex",
                "symbol": "EURUSD",
                "direction": "buy",
                "entry_price": 1.0845,
                "target_price": 1.0890,
                "stop_loss": 1.0820,
                "confidence_level": 78.5,
                "time_frame": "1h",
                "analysis_type": "ai",
                "reasoning": "تحليل RSI يظهر إشارة شراء قوية مع كسر مستوى المقاومة عند 1.0840. المؤشرات الفنية تدعم الاتجاه الصاعد."
            },
            {
                "platform": "binance", 
                "asset_type": "crypto",
                "symbol": "BTCUSDT",
                "direction": "sell",
                "entry_price": 43250,
                "target_price": 42800,
                "stop_loss": 43500,
                "confidence_level": 72.3,
                "time_frame": "4h",
                "analysis_type": "ai",
                "reasoning": "نموذج الرأس والكتفين يشير إلى انعكاس هبوطي محتمل. حجم التداول يدعم هذا التحليل."
            }
        ]
        
        created_count = 0
        for rec_data in ai_recommendations:
            rec = TradingRecommendation(**rec_data, id=str(uuid.uuid4()), timestamp=datetime.now(timezone.utc))
            db.recommendations.insert_one(rec.dict())
            
            # إرسال إلى Telegram
            settings = db.settings.find_one({"id": "main_settings"}) or {"telegram_enabled": True, "language": "ar"}
            if settings.get("telegram_enabled", True):
                message = format_recommendation_message(rec, settings.get("language", "ar"))
                send_telegram_message(message)
            
            created_count += 1
        
        return {"success": True, "recommendations_created": created_count}
    except Exception as e:
        logging.error(f"خطأ في تحليل الذكاء الاصطناعي: {e}")
        raise HTTPException(status_code=500, detail="خطأ في تحليل الذكاء الاصطناعي")

@app.post("/api/telegram/test")
async def test_telegram():
    """اختبار إرسال رسالة Telegram"""
    try:
        message = "🤖 اختبار اتصال بوت التداول الذكي\n\nالبوت يعمل بشكل صحيح! ✅"
        success = send_telegram_message(message)
        return {"success": success, "message": "تم اختبار Telegram"}
    except Exception as e:
        logging.error(f"خطأ في اختبار Telegram: {e}")
        raise HTTPException(status_code=500, detail="خطأ في اختبار Telegram")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
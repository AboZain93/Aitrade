import React, { useState, useEffect } from 'react';
import './App.css';
import { 
  TrendingUp, 
  TrendingDown, 
  Settings, 
  BarChart3, 
  Globe, 
  Moon, 
  Sun, 
  Plus, 
  Send,
  RefreshCw,
  Bot,
  Target,
  DollarSign,
  Activity,
  Users,
  Calendar,
  Clock,
  Award,
  AlertCircle
} from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL;

function App() {
  const [currentTab, setCurrentTab] = useState('dashboard');
  const [language, setLanguage] = useState('ar');
  const [theme, setTheme] = useState('dark');
  const [recommendations, setRecommendations] = useState([]);
  const [marketData, setMarketData] = useState([]);
  const [analytics, setAnalytics] = useState({});
  const [loading, setLoading] = useState(false);
  const [settings, setSettings] = useState({});
  
  // نموذج التوصية الجديدة
  const [newRecommendation, setNewRecommendation] = useState({
    platform: 'binance',
    asset_type: 'forex',
    symbol: '',
    direction: 'buy',
    entry_price: '',
    target_price: '',
    stop_loss: '',
    confidence_level: 75,
    time_frame: '1h',
    reasoning: ''
  });

  // النصوص بالعربية والإنجليزية
  const texts = {
    ar: {
      title: 'منصة التداول الذكية',
      dashboard: 'لوحة المعلومات',
      recommendations: 'التوصيات',
      analytics: 'الإحصائيات',
      settings: 'الإعدادات',
      createRecommendation: 'إنشاء توصية',
      marketOverview: 'نظرة عامة على السوق',
      latestRecommendations: 'أحدث التوصيات',
      totalRecommendations: 'إجمالي التوصيات',
      successRate: 'معدل النجاح',
      aiRecommendations: 'توصيات الذكاء الاصطناعي',
      manualRecommendations: 'التوصيات اليدوية',
      winningTrades: 'الصفقات الرابحة',
      losingTrades: 'الصفقات الخاسرة',
      platform: 'المنصة',
      symbol: 'الرمز',
      direction: 'الاتجاه',
      entry: 'الدخول',
      target: 'الهدف',
      stopLoss: 'وقف الخسارة',
      confidence: 'الثقة',
      timeframe: 'الإطار الزمني',
      reasoning: 'التحليل',
      type: 'النوع',
      status: 'الحالة',
      createNew: 'إنشاء جديد',
      save: 'حفظ',
      cancel: 'إلغاء',
      buy: 'شراء',
      sell: 'بيع',
      call: 'كول',
      put: 'بوت',
      forex: 'العملات',
      crypto: 'العملات الرقمية',
      stocks: 'الأسهم',
      commodities: 'السلع',
      binaryOptions: 'الخيارات الثنائية',
      ai: 'ذكاء اصطناعي',
      manual: 'يدوي',
      active: 'نشط',
      closed: 'مغلق',
      language: 'اللغة',
      theme: 'المظهر',
      dark: 'داكن',
      light: 'فاتح',
      telegramEnabled: 'تفعيل التيليجرام',
      aiAnalysisEnabled: 'تفعيل التحليل الذكي',
      selectedPlatform: 'المنصة المختارة',
      runAiAnalysis: 'تشغيل التحليل الذكي',
      testTelegram: 'اختبار التيليجرام',
      price: 'السعر',
      change: 'التغير',
      volume: 'الحجم'
    },
    en: {
      title: 'Smart Trading Platform',
      dashboard: 'Dashboard',
      recommendations: 'Recommendations',
      analytics: 'Analytics',
      settings: 'Settings',
      createRecommendation: 'Create Recommendation',
      marketOverview: 'Market Overview',
      latestRecommendations: 'Latest Recommendations',
      totalRecommendations: 'Total Recommendations',
      successRate: 'Success Rate',
      aiRecommendations: 'AI Recommendations',
      manualRecommendations: 'Manual Recommendations',
      winningTrades: 'Winning Trades',
      losingTrades: 'Losing Trades',
      platform: 'Platform',
      symbol: 'Symbol',
      direction: 'Direction',
      entry: 'Entry',
      target: 'Target',
      stopLoss: 'Stop Loss',
      confidence: 'Confidence',
      timeframe: 'Timeframe',
      reasoning: 'Analysis',
      type: 'Type',
      status: 'Status',
      createNew: 'Create New',
      save: 'Save',
      cancel: 'Cancel',
      buy: 'Buy',
      sell: 'Sell',
      call: 'Call',
      put: 'Put',
      forex: 'Forex',
      crypto: 'Crypto',
      stocks: 'Stocks',
      commodities: 'Commodities',
      binaryOptions: 'Binary Options',
      ai: 'AI',
      manual: 'Manual',
      active: 'Active',
      closed: 'Closed',
      language: 'Language',
      theme: 'Theme',
      dark: 'Dark',
      light: 'Light',
      telegramEnabled: 'Telegram Enabled',
      aiAnalysisEnabled: 'AI Analysis Enabled',
      selectedPlatform: 'Selected Platform',
      runAiAnalysis: 'Run AI Analysis',
      testTelegram: 'Test Telegram',
      price: 'Price',
      change: 'Change',
      volume: 'Volume'
    }
  };

  const t = texts[language];

  // جلب البيانات عند تحميل الصفحة
  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    setLoading(true);
    try {
      const [recsRes, marketRes, analyticsRes, settingsRes] = await Promise.all([
        fetch(`${API_URL}/api/recommendations`),
        fetch(`${API_URL}/api/market-data`),
        fetch(`${API_URL}/api/analytics`),
        fetch(`${API_URL}/api/settings`)
      ]);

      if (recsRes.ok) {
        const recsData = await recsRes.json();
        setRecommendations(recsData.recommendations || []);
      }

      if (marketRes.ok) {
        const marketDataRes = await marketRes.json();
        setMarketData(marketDataRes.market_data || []);
      }

      if (analyticsRes.ok) {
        const analyticsData = await analyticsRes.json();
        setAnalytics(analyticsData.analytics || {});
      }

      if (settingsRes.ok) {
        const settingsData = await settingsRes.json();
        setSettings(settingsData.settings || {});
        setLanguage(settingsData.settings?.language || 'ar');
        setTheme(settingsData.settings?.theme || 'dark');
      }
    } catch (error) {
      console.error('Error loading data:', error);
    }
    setLoading(false);
  };

  const createRecommendation = async () => {
    setLoading(true);
    try {
      const response = await fetch(`${API_URL}/api/recommendations`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          ...newRecommendation,
          analysis_type: 'manual',
          entry_price: parseFloat(newRecommendation.entry_price) || null,
          target_price: parseFloat(newRecommendation.target_price) || null,
          stop_loss: parseFloat(newRecommendation.stop_loss) || null
        })
      });

      if (response.ok) {
        setNewRecommendation({
          platform: 'binance',
          asset_type: 'forex',
          symbol: '',
          direction: 'buy',
          entry_price: '',
          target_price: '',
          stop_loss: '',
          confidence_level: 75,
          time_frame: '1h',
          reasoning: ''
        });
        loadData();
        setCurrentTab('recommendations');
      }
    } catch (error) {
      console.error('Error creating recommendation:', error);
    }
    setLoading(false);
  };

  const runAiAnalysis = async () => {
    setLoading(true);
    try {
      const response = await fetch(`${API_URL}/api/ai-analysis`, {
        method: 'POST'
      });

      if (response.ok) {
        loadData();
      }
    } catch (error) {
      console.error('Error running AI analysis:', error);
    }
    setLoading(false);
  };

  const testTelegram = async () => {
    setLoading(true);
    try {
      await fetch(`${API_URL}/api/telegram/test`, {
        method: 'POST'
      });
    } catch (error) {
      console.error('Error testing Telegram:', error);
    }
    setLoading(false);
  };

  const updateSettings = async (newSettings) => {
    try {
      const response = await fetch(`${API_URL}/api/settings`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(newSettings)
      });

      if (response.ok) {
        setSettings(newSettings);
        setLanguage(newSettings.language);
        setTheme(newSettings.theme);
      }
    } catch (error) {
      console.error('Error updating settings:', error);
    }
  };

  // مكونات الواجهة
  const StatCard = ({ title, value, icon: Icon, color = 'blue' }) => (
    <div className={`stat-card ${color}`}>
      <div className="stat-icon">
        <Icon size={24} />
      </div>
      <div className="stat-content">
        <h3>{value}</h3>
        <p>{title}</p>
      </div>
    </div>
  );

  const MarketCard = ({ symbol, price, change, changePercent, volume }) => (
    <div className="market-card">
      <div className="market-header">
        <h4>{symbol}</h4>
        <span className={`market-change ${change >= 0 ? 'positive' : 'negative'}`}>
          {change >= 0 ? <TrendingUp size={16} /> : <TrendingDown size={16} />}
        </span>
      </div>
      <div className="market-price">${Number(price).toLocaleString()}</div>
      <div className={`market-change-text ${change >= 0 ? 'positive' : 'negative'}`}>
        {change >= 0 ? '+' : ''}{Number(change).toFixed(4)} ({Number(changePercent).toFixed(2)}%)
      </div>
      <div className="market-volume">Vol: {Number(volume).toLocaleString()}</div>
    </div>
  );

  const RecommendationCard = ({ rec }) => (
    <div className="recommendation-card">
      <div className="rec-header">
        <div className="rec-platform">{rec.platform}</div>
        <div className={`rec-type ${rec.analysis_type}`}>
          {rec.analysis_type === 'ai' ? <Bot size={16} /> : <Users size={16} />}
          {rec.analysis_type === 'ai' ? t.ai : t.manual}
        </div>
      </div>
      
      <div className="rec-content">
        <div className="rec-symbol">{rec.symbol}</div>
        <div className={`rec-direction ${rec.direction}`}>
          {rec.direction === 'buy' || rec.direction === 'call' ? 
            <TrendingUp size={16} /> : <TrendingDown size={16} />
          }
          {t[rec.direction] || rec.direction}
        </div>
      </div>
      
      <div className="rec-details">
        {rec.entry_price && <div><span>{t.entry}:</span> ${rec.entry_price}</div>}
        {rec.target_price && <div><span>{t.target}:</span> ${rec.target_price}</div>}
        {rec.stop_loss && <div><span>{t.stopLoss}:</span> ${rec.stop_loss}</div>}
        <div><span>{t.confidence}:</span> {rec.confidence_level}%</div>
        <div><span>{t.timeframe}:</span> {rec.time_frame}</div>
      </div>
      
      <div className="rec-analysis">{rec.reasoning}</div>
      
      <div className="rec-footer">
        <div className="rec-time">
          <Clock size={14} />
          {new Date(rec.timestamp).toLocaleString(language === 'ar' ? 'ar-SA' : 'en-US')}
        </div>
        <div className={`rec-status ${rec.status}`}>{t[rec.status] || rec.status}</div>
      </div>
    </div>
  );

  return (
    <div className={`App ${theme} ${language}`} dir={language === 'ar' ? 'rtl' : 'ltr'}>
      <nav className="navbar">
        <div className="nav-brand">
          <Activity className="brand-icon" />
          <span className="brand-text">{t.title}</span>
        </div>
        
        <div className="nav-tabs">
          <button 
            className={`nav-tab ${currentTab === 'dashboard' ? 'active' : ''}`}
            onClick={() => setCurrentTab('dashboard')}
          >
            <BarChart3 size={20} />
            {t.dashboard}
          </button>
          <button 
            className={`nav-tab ${currentTab === 'recommendations' ? 'active' : ''}`}
            onClick={() => setCurrentTab('recommendations')}
          >
            <Target size={20} />
            {t.recommendations}
          </button>
          <button 
            className={`nav-tab ${currentTab === 'create' ? 'active' : ''}`}
            onClick={() => setCurrentTab('create')}
          >
            <Plus size={20} />
            {t.createRecommendation}
          </button>
          <button 
            className={`nav-tab ${currentTab === 'analytics' ? 'active' : ''}`}
            onClick={() => setCurrentTab('analytics')}
          >
            <BarChart3 size={20} />
            {t.analytics}
          </button>
          <button 
            className={`nav-tab ${currentTab === 'settings' ? 'active' : ''}`}
            onClick={() => setCurrentTab('settings')}
          >
            <Settings size={20} />
            {t.settings}
          </button>
        </div>

        <div className="nav-actions">
          <button className="action-btn" onClick={runAiAnalysis} disabled={loading}>
            <Bot size={20} />
            {t.runAiAnalysis}
          </button>
          <button 
            className="theme-toggle" 
            onClick={() => {
              const newTheme = theme === 'dark' ? 'light' : 'dark';
              setTheme(newTheme);
              updateSettings({...settings, theme: newTheme});
            }}
          >
            {theme === 'dark' ? <Sun size={20} /> : <Moon size={20} />}
          </button>
          <button 
            className="lang-toggle" 
            onClick={() => {
              const newLang = language === 'ar' ? 'en' : 'ar';
              setLanguage(newLang);
              updateSettings({...settings, language: newLang});
            }}
          >
            <Globe size={20} />
            {language.toUpperCase()}
          </button>
        </div>
      </nav>

      <main className="main-content">
        {currentTab === 'dashboard' && (
          <div className="dashboard">
            <div className="page-header">
              <h1>{t.dashboard}</h1>
              <button className="refresh-btn" onClick={loadData} disabled={loading}>
                <RefreshCw size={20} className={loading ? 'spinning' : ''} />
              </button>
            </div>

            <div className="stats-grid">
              <StatCard 
                title={t.totalRecommendations} 
                value={analytics.total_recommendations || 0} 
                icon={Target} 
                color="blue" 
              />
              <StatCard 
                title={t.successRate} 
                value={`${analytics.success_rate || 0}%`} 
                icon={Award} 
                color="green" 
              />
              <StatCard 
                title={t.aiRecommendations} 
                value={analytics.ai_recommendations || 0} 
                icon={Bot} 
                color="purple" 
              />
              <StatCard 
                title={t.winningTrades} 
                value={analytics.winning_trades || 0} 
                icon={TrendingUp} 
                color="green" 
              />
            </div>

            <div className="dashboard-grid">
              <div className="dashboard-section">
                <h2>{t.marketOverview}</h2>
                <div className="market-grid">
                  {marketData.map((market, index) => (
                    <MarketCard key={index} {...market} />
                  ))}
                </div>
              </div>

              <div className="dashboard-section">
                <h2>{t.latestRecommendations}</h2>
                <div className="recommendations-list">
                  {recommendations.slice(0, 3).map((rec, index) => (
                    <RecommendationCard key={index} rec={rec} />
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {currentTab === 'recommendations' && (
          <div className="recommendations">
            <div className="page-header">
              <h1>{t.recommendations}</h1>
              <button className="primary-btn" onClick={() => setCurrentTab('create')}>
                <Plus size={20} />
                {t.createNew}
              </button>
            </div>

            <div className="recommendations-grid">
              {recommendations.map((rec, index) => (
                <RecommendationCard key={index} rec={rec} />
              ))}
            </div>
          </div>
        )}

        {currentTab === 'create' && (
          <div className="create-recommendation">
            <div className="page-header">
              <h1>{t.createRecommendation}</h1>
            </div>

            <div className="create-form">
              <div className="form-grid">
                <div className="form-group">
                  <label>{t.platform}</label>
                  <select 
                    value={newRecommendation.platform}
                    onChange={(e) => setNewRecommendation({...newRecommendation, platform: e.target.value})}
                  >
                    <option value="binance">Binance</option>
                    <option value="metatrader4">MetaTrader 4</option>
                    <option value="metatrader5">MetaTrader 5</option>
                    <option value="pocket_option">Pocket Option</option>
                    <option value="quotex">Quotex</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>{t.type}</label>
                  <select 
                    value={newRecommendation.asset_type}
                    onChange={(e) => setNewRecommendation({...newRecommendation, asset_type: e.target.value})}
                  >
                    <option value="forex">{t.forex}</option>
                    <option value="crypto">{t.crypto}</option>
                    <option value="stocks">{t.stocks}</option>
                    <option value="commodities">{t.commodities}</option>
                    <option value="binary_options">{t.binaryOptions}</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>{t.symbol}</label>
                  <input 
                    type="text" 
                    value={newRecommendation.symbol}
                    onChange={(e) => setNewRecommendation({...newRecommendation, symbol: e.target.value})}
                    placeholder="EURUSD, BTCUSDT, etc."
                  />
                </div>

                <div className="form-group">
                  <label>{t.direction}</label>
                  <select 
                    value={newRecommendation.direction}
                    onChange={(e) => setNewRecommendation({...newRecommendation, direction: e.target.value})}
                  >
                    <option value="buy">{t.buy}</option>
                    <option value="sell">{t.sell}</option>
                    <option value="call">{t.call}</option>
                    <option value="put">{t.put}</option>
                  </select>
                </div>

                <div className="form-group">
                  <label>{t.entry}</label>
                  <input 
                    type="number" 
                    step="any"
                    value={newRecommendation.entry_price}
                    onChange={(e) => setNewRecommendation({...newRecommendation, entry_price: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label>{t.target}</label>
                  <input 
                    type="number" 
                    step="any"
                    value={newRecommendation.target_price}
                    onChange={(e) => setNewRecommendation({...newRecommendation, target_price: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label>{t.stopLoss}</label>
                  <input 
                    type="number" 
                    step="any"
                    value={newRecommendation.stop_loss}
                    onChange={(e) => setNewRecommendation({...newRecommendation, stop_loss: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label>{t.timeframe}</label>
                  <select 
                    value={newRecommendation.time_frame}
                    onChange={(e) => setNewRecommendation({...newRecommendation, time_frame: e.target.value})}
                  >
                    <option value="5min">5 دقائق</option>
                    <option value="15min">15 دقيقة</option>
                    <option value="1h">ساعة</option>
                    <option value="4h">4 ساعات</option>
                    <option value="1d">يوم</option>
                  </select>
                </div>
              </div>

              <div className="form-group full-width">
                <label>{t.confidence} ({newRecommendation.confidence_level}%)</label>
                <input 
                  type="range" 
                  min="0" 
                  max="100" 
                  value={newRecommendation.confidence_level}
                  onChange={(e) => setNewRecommendation({...newRecommendation, confidence_level: parseInt(e.target.value)})}
                  className="confidence-slider"
                />
              </div>

              <div className="form-group full-width">
                <label>{t.reasoning}</label>
                <textarea 
                  rows="4"
                  value={newRecommendation.reasoning}
                  onChange={(e) => setNewRecommendation({...newRecommendation, reasoning: e.target.value})}
                  placeholder={language === 'ar' ? 'اشرح سبب هذه التوصية...' : 'Explain the reasoning for this recommendation...'}
                />
              </div>

              <div className="form-actions">
                <button 
                  className="primary-btn" 
                  onClick={createRecommendation} 
                  disabled={loading || !newRecommendation.symbol || !newRecommendation.reasoning}
                >
                  <Send size={20} />
                  {t.save}
                </button>
              </div>
            </div>
          </div>
        )}

        {currentTab === 'analytics' && (
          <div className="analytics">
            <div className="page-header">
              <h1>{t.analytics}</h1>
            </div>

            <div className="analytics-grid">
              <div className="analytics-section">
                <h2>الإحصائيات العامة</h2>
                <div className="stats-grid">
                  <StatCard title={t.totalRecommendations} value={analytics.total_recommendations || 0} icon={Target} />
                  <StatCard title={t.successRate} value={`${analytics.success_rate || 0}%`} icon={Award} color="green" />
                  <StatCard title={t.winningTrades} value={analytics.winning_trades || 0} icon={TrendingUp} color="green" />
                  <StatCard title={t.losingTrades} value={analytics.losing_trades || 0} icon={TrendingDown} color="red" />
                </div>
              </div>

              <div className="analytics-section">
                <h2>أنواع التوصيات</h2>
                <div className="stats-grid">
                  <StatCard title={t.aiRecommendations} value={analytics.ai_recommendations || 0} icon={Bot} color="purple" />
                  <StatCard title={t.manualRecommendations} value={analytics.manual_recommendations || 0} icon={Users} color="blue" />
                </div>
              </div>

              {analytics.best_assets && analytics.best_assets.length > 0 && (
                <div className="analytics-section">
                  <h2>أفضل الأصول</h2>
                  <div className="best-assets">
                    {analytics.best_assets.map((asset, index) => (
                      <div key={index} className="asset-item">
                        <span className="asset-symbol">{asset._id}</span>
                        <span className="asset-count">{asset.count} صفقة رابحة</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        {currentTab === 'settings' && (
          <div className="settings">
            <div className="page-header">
              <h1>{t.settings}</h1>
            </div>

            <div className="settings-sections">
              <div className="settings-section">
                <h2>الإعدادات العامة</h2>
                
                <div className="setting-group">
                  <label>{t.selectedPlatform}</label>
                  <select 
                    value={settings.selected_platform || 'binance'}
                    onChange={(e) => updateSettings({...settings, selected_platform: e.target.value})}
                  >
                    <option value="binance">Binance</option>
                    <option value="metatrader4">MetaTrader 4</option>
                    <option value="metatrader5">MetaTrader 5</option>
                    <option value="pocket_option">Pocket Option</option>
                    <option value="quotex">Quotex</option>
                  </select>
                </div>

                <div className="setting-group">
                  <label>{t.language}</label>
                  <select 
                    value={language}
                    onChange={(e) => {
                      setLanguage(e.target.value);
                      updateSettings({...settings, language: e.target.value});
                    }}
                  >
                    <option value="ar">العربية</option>
                    <option value="en">English</option>
                  </select>
                </div>

                <div className="setting-group">
                  <label>{t.theme}</label>
                  <select 
                    value={theme}
                    onChange={(e) => {
                      setTheme(e.target.value);
                      updateSettings({...settings, theme: e.target.value});
                    }}
                  >
                    <option value="dark">{t.dark}</option>
                    <option value="light">{t.light}</option>
                  </select>
                </div>
              </div>

              <div className="settings-section">
                <h2>إعدادات التيليجرام والذكاء الاصطناعي</h2>
                
                <div className="setting-group">
                  <label>
                    <input 
                      type="checkbox" 
                      checked={settings.telegram_enabled || false}
                      onChange={(e) => updateSettings({...settings, telegram_enabled: e.target.checked})}
                    />
                    {t.telegramEnabled}
                  </label>
                </div>

                <div className="setting-group">
                  <label>
                    <input 
                      type="checkbox" 
                      checked={settings.ai_analysis_enabled || false}
                      onChange={(e) => updateSettings({...settings, ai_analysis_enabled: e.target.checked})}
                    />
                    {t.aiAnalysisEnabled}
                  </label>
                </div>

                <div className="setting-actions">
                  <button className="secondary-btn" onClick={testTelegram} disabled={loading}>
                    <Send size={20} />
                    {t.testTelegram}
                  </button>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      {loading && (
        <div className="loading-overlay">
          <div className="loading-spinner">
            <RefreshCw className="spinning" />
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
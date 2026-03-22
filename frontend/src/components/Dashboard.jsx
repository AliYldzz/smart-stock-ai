import React, { useState, useEffect } from "react";
import { runForecast, fetchAllProducts } from "../services/forecastService";
import { Bot, Calendar, TrendingUp, RefreshCw, CheckCircle2, ChevronDown, Activity, PackageSearch } from "lucide-react";

// Chart.js Entegrasyonu
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Filler,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

import "./Dashboard.css";

// ChartJS Kayıt
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Filler,
  Legend
);

const Dashboard = () => {
  const [forecasts, setForecasts] = useState([]);
  const [products, setProducts] = useState([]);
  const [selectedProductId, setSelectedProductId] = useState("");
  
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState(null);
  const [notification, setNotification] = useState("");

  useEffect(() => {
    const loadProducts = async () => {
      try {
        const data = await fetchAllProducts();
        setProducts(data || []);
      } catch (err) {
        console.error("Ürünler yüklenemedi", err);
      }
    };
    loadProducts();
  }, []);

  const handleRunAI = async () => {
    if (!selectedProductId) return;
    
    setIsGenerating(true);
    setError(null);
    setNotification("");
    setForecasts([]); // Temiz Timeline Başlangıcı
    
    try {
      const data = await runForecast(selectedProductId);
      setForecasts(data || []);
      
      setNotification("Seçili ürünün dinamik AI analizi tamamlandı!");
      setTimeout(() => setNotification(""), 3500); 
    } catch (err) {
      console.error("Dashboard RunAI Hatası:", err);
      setError("AI Tahmin verileri üretilemedi. Lütfen backend'i manuel kontrol edin.");
    } finally {
      setIsGenerating(false);
    }
  };

  // ==========================================
  // CHART.JS OPTİONLARI VE VERİ (Electric Blue)
  // ==========================================
  const chartData = {
    labels: forecasts.map(item => item.forecastDate),
    datasets: [
      {
        fill: true,
        label: 'Beklenen Satış Adedi',
        data: forecasts.map(item => item.predictedQuantity),
        borderColor: '#38bdf8', // Parlayan Electric Blue
        backgroundColor: 'rgba(56, 189, 248, 0.15)', // Yarı saydam mavi dolgu
        borderWidth: 3,
        tension: 0.4, // Çizgilerin dalgalı ve pürüzsüz görünmesini sağlar
        pointBackgroundColor: '#0f172a',
        pointBorderColor: '#38bdf8',
        pointBorderWidth: 2,
        pointRadius: 5,
        pointHoverRadius: 8,
        pointHoverBackgroundColor: '#4ade80', // Hover anında (üzerine gelince) yeşil nokta
        pointHoverBorderColor: '#ffffff',
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false, // Sade görünüm
      },
      tooltip: {
        backgroundColor: 'rgba(15, 23, 42, 0.9)',
        titleColor: '#93c5fd',
        bodyColor: '#f1f5f9',
        bodyFont: {
          size: 14,
          weight: 'bold'
        },
        borderColor: 'rgba(56, 189, 248, 0.3)',
        borderWidth: 1,
        padding: 12,
        displayColors: false,
        callbacks: {
          label: function(context) {
            return `${context.parsed.y} Adet Satış Bekleniyor`;
          }
        }
      },
    },
    scales: {
      y: {
        beginAtZero: true,
        grid: {
          color: 'rgba(255, 255, 255, 0.05)',
        },
        ticks: {
          color: '#94a3b8',
          // Max değere göre dinamik artış aralığı
          stepSize: Math.ceil(Math.max(...(forecasts.length ? forecasts.map(f => f.predictedQuantity) : [10])) / 5) || 5
        }
      },
      x: {
        grid: {
          display: false,
        },
        ticks: {
          color: '#94a3b8',
        }
      },
    },
  };

  // --- ZİRVE NOKTASI VE AI İNSIGHT HESAPLAMALARI ---
  const maxPredictedQuantity = forecasts.length > 0 
    ? Math.max(...forecasts.map(f => f.predictedQuantity)) 
    : 0;

  const busiestDay = forecasts.length > 0 
    ? forecasts.find(f => f.predictedQuantity === maxPredictedQuantity)?.forecastDate 
    : null;

  return (
    <div className="dashboard-container">
      
      {/* Toast */}
      {notification && (
        <div className="toast-notification">
          <CheckCircle2 size={24} className="toast-icon"/>
          <span>{notification}</span>
        </div>
      )}

      <header className="dashboard-header">
        <h1>SmartStock AI Platform</h1>
        <p>Geçmiş mağaza verilerini Scikit-Learn veri bilimi algoritmalarıyla analiz ederek gelecek 7 günün satış öngörülerini kusursuz bir isabetle çıkartan akıllı tahmin asistanınız.</p>
        
        {/* Ürün Seçici UI */}
        <div className="product-selector-container">
          {products.length === 0 ? (
            <>
              <div className="select-wrapper">
                <div className="skeleton skeleton-select"></div>
              </div>
              <div className="skeleton skeleton-btn"></div>
            </>
          ) : (
            <>
              <div className="select-wrapper">
                <select 
                  className="product-select"
                  value={selectedProductId}
                  onChange={(e) => setSelectedProductId(e.target.value)}
                  disabled={isGenerating}
                >
                  <option value="" disabled>Lütfen analiz için veritabanından bir ürün seçin...</option>
                  {/* İsim Standardizasyonu: (Kategori) eki tamamen kaldırıldı! */}
                  {products.map(p => (
                    <option key={p.id} value={p.id}>{p.name}</option>
                  ))}
                </select>
                <ChevronDown className="select-icon" size={20} />
              </div>

              <button 
                className={`generate-btn ${isGenerating ? 'generating' : ''}`}
                onClick={handleRunAI}
                disabled={isGenerating || !selectedProductId}
              >
                <RefreshCw className={`btn-icon ${isGenerating ? 'spin' : ''}`} size={20} />
                {isGenerating ? "Yapay Zeka Çalışıyor..." : "Seçili Ürünü Analiz Et"}
              </button>
            </>
          )}
        </div>
      </header>

      {/* SKELETON HAYALET EKRANI (Yükleniyor) */}
      {isGenerating && (
        <main className="dashboard-main skeleton-wrapper">
          
          <div className="timeline-header">
            <div className="skeleton skeleton-text" style={{width: '300px', height: '2rem'}}></div>
          </div>
          
          {/* Skeleton Chart */}
          <div className="chart-container-modern skeleton skeleton-chart"></div>

          {/* Skeleton AI Insight */}
          <div className="ai-insight-text skeleton" style={{borderColor: 'transparent'}}>
            <div className="skeleton-text" style={{width: '60%'}}></div>
          </div>

          {/* Skeleton Cards */}
          <div className="forecast-grid-container">
            {Array.from({ length: 7 }).map((_, index) => (
              <div key={index} className="forecast-day-card skeleton skeleton-card"></div>
            ))}
          </div>

          <div className="loader-modern" style={{marginTop: '2rem'}}>
            <Activity size={32} className="spin loader-icon" />
            <p>Yapay Zeka {products.find(p => p.id === selectedProductId)?.name || "ürün"} verilerini analiz ediyor, bu işlem Cloud Server'da yaklaşık 30 saniye sürebilir...</p>
          </div>
        </main>
      )}

      {error && <div className="error-message">{error}</div>}

      {/* İlk Görünüm (Açılış Ekranı) */}
      {!isGenerating && !error && forecasts.length === 0 && (
        <div className="empty-state-modern">
          <div className="empty-state-icon-wrap">
            <PackageSearch size={56} className="empty-state-icon" />
          </div>
          <p>Yapay zeka asistanını başlatmak için lütfen yukarıdan analiz etmek istediğiniz bir ürünü seçin.</p>
        </div>
      )}

      {/* Analiz Sonucu: GRAFİK + Timeline (Akış Çizgisi) Ekranı */}
      {!isGenerating && !error && forecasts.length > 0 && (
        <main className="dashboard-main">
          
          <div className="timeline-header">
            <Bot size={28} className="robot-icon" />
            <h2>{forecasts[0]?.productName || 'Seçili Ürün'} : Önümüzdeki 7 Gün</h2>
          </div>

          {/* SNEAK PEEK: Electric Blue Line Chart */}
          <div className="chart-container-modern">
            <Line data={chartData} options={chartOptions} />
          </div>

          {/* AI INSIGHT PANELİ */}
          <div className="ai-insight-text">
             <Bot size={22} className="insight-icon" />
             <span><strong>AI Analizi:</strong> Haftanın en yoğun talep günü <strong>{busiestDay}</strong> tarihi olarak öngörülmektedir.</span>
          </div>

          <div className="forecast-grid-container">
            {forecasts.map((item, index) => {
              const isPeak = item.predictedQuantity === maxPredictedQuantity;
              return (
              <div key={index} className={`forecast-day-card ${isPeak ? 'peak-card' : ''}`}>
                
                {/* Sol/Üst: Tarih */}
                <div className="forecast-day-date">
                  <Calendar size={16} className={`date-icon ${isPeak ? 'peak-icon' : ''}`} />
                  <span>{item.forecastDate}</span>
                </div>
                
                {/* Orta/Alt: Adet Sayısı ve Metin */}
                <div className="forecast-day-content">
                  <span className="forecast-day-text">
                    <strong className={isPeak ? 'peak-strong' : ''}>{item.predictedQuantity}</strong> 
                    <span className="trend-text-wrap">
                      TAHMİN EDİLEN SATIŞ <TrendingUp size={16} className="trend-icon-inline" />
                    </span>
                  </span>
                </div>
                
              </div>
            )})}
          </div>

        </main>
      )}
    </div>
  );
};

export default Dashboard;

// ANTIGRAVITY / VITE BAĞLANTI PROMTU
const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8081";

// Sadece veritabanından mevcut olan tahminleri okur
export const fetchAllForecasts = async () => {
    try {
        console.log("İstek gönderilen adres (Tahminler):", `${API_BASE_URL}/api/forecast`);
        const response = await fetch(`${API_BASE_URL}/api/forecast`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Mevcut tahmin verisi çekilirken hata:", error);
        throw error;
    }
};

// MongoDB'deki Tüm Ürünleri Çeker (Dropdown İçin)
export const fetchAllProducts = async () => {
    try {
        console.log("İstek gönderilen adres (Ürünler):", `${API_BASE_URL}/api/products`);
        const response = await fetch(`${API_BASE_URL}/api/products`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("Ürün listesi çekilirken hata:", error);
        throw error;
    }
};
  
// Gerçek zamanlı Python Scikit-Learn Modelini (Belli Bir Ürün İçin) tetikler
export const runForecast = async (productId) => {
    try {
        // Dinamik URL: Product ID verilmişse parametreli git, yoksa default çalışsın
        const url = productId ? `${API_BASE_URL}/api/forecast/run?productId=${productId}` : `${API_BASE_URL}/api/forecast/run`;
        
        console.log("İstek gönderilen adres (AI Tetikleme):", url);
        const response = await fetch(url);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error("AI satış tahmini üretilirken hata:", error);
        throw error;
    }
};

// Sadece veritabanından mevcut olan tahminleri okur
export const fetchAllForecasts = async () => {
    try {
      const response = await fetch("http://localhost:8081/api/forecast");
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
      const response = await fetch("http://localhost:8081/api/products");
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
      const url = productId ? `http://localhost:8081/api/forecast/run?productId=${productId}` : "http://localhost:8081/api/forecast/run";
      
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
